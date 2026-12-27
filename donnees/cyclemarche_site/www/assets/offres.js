(() => {
  const conteneur = document.getElementById("liste-offres");
  const compteur = document.getElementById("compteur-offres");
  const champRecherche = document.getElementById("recherche");
  const selectCat = document.getElementById("filtre-categorie");
  const btnPlus = document.getElementById("btn-charger-plus");

  let toutesOffres = [];
  let limite = 6;

  function formaterPrix(val) {
    return val.toFixed(2).replace(".", ",") + " €";
  }

  function afficher() {
    const requete = champRecherche.value.trim().toLowerCase();
    const cat = selectCat.value;

    const filtrees = toutesOffres.filter((o) => {
      const okCat = cat === "Toutes" || o.categorie === cat;
      const okTexte = !requete || o.titre.toLowerCase().includes(requete) || o.ville.toLowerCase().includes(requete);
      return okCat && okTexte;
    });

    const visibles = filtrees.slice(0, limite);
    compteur.textContent = `${visibles.length} offre(s) affichée(s) sur ${filtrees.length}`;

    if (visibles.length === 0) {
      conteneur.innerHTML = '<p class="aucun-resultat">Aucune offre ne correspond aux critères.</p>';
    } else {
      conteneur.innerHTML = visibles.map((o) => `
        <article class="offre-card" data-id="${o.id}" data-categorie="${o.categorie}">
          <h3>${o.titre}</h3>
          <p class="meta">Catégorie : <span class="offre-cat">${o.categorie}</span> · Agence : <span class="offre-ville">${o.ville}</span></p>
          <p class="prix-bloc">
            <span class="prix-actuel">${formaterPrix(o.prix_ttc)}</span>
            <span class="badge-promo">-${o.remise_pct}%</span>
          </p>
        </article>
      `).join("");
    }

    if (visibles.length >= filtrees.length) {
      btnPlus.disabled = true;
      btnPlus.textContent = "Toutes les offres sont affichées";
    } else {
      btnPlus.disabled = false;
      btnPlus.textContent = "Charger plus d'offres";
    }
  }

  btnPlus.addEventListener("click", () => {
    limite += 6;
    afficher();
  });

  champRecherche.addEventListener("input", () => {
    limite = 12;
    afficher();
  });

  selectCat.addEventListener("change", () => {
    limite = 12;
    afficher();
  });

  // Délai réaliste de 250 ms pour illustrer l'attente du DOM dynamique
  setTimeout(() => {
    fetch("/api/offres.json")
      .then((res) => res.json())
      .then((data) => {
        toutesOffres = data.offres;
        afficher();
      })
      .catch(() => {
        conteneur.innerHTML = '<p class="erreur">Erreur de chargement des offres.</p>';
      });
  }, 250);
})();
