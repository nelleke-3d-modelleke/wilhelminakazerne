# Wilhelminakazerne (muziekschool, CKB), Bergen op Zoom – FreeCAD-model

<a href="https://nelleke-3d-modelleke.github.io/wilhelminakazerne/"><img src="https://raw.githubusercontent.com/nelleke-3d-modelleke/.github/main/profile/beeld/logo.png" align="right" width="130" alt="Nelleke 3D Modelleke"></a>

**[Vlieg rond dit model in je browser](https://nelleke-3d-modelleke.github.io/wilhelminakazerne/)**

![wilhelminakazerne](renders/geheel.png)


Kazernegebouw uit 1899 naar ontwerp van J. Scheffer, Burgemeester Stulemeijerlaan 3. Na het vertrek van het leger verbouwd tot muziek- en balletschool, nu Centrum voor de Kunsten (CKB). Alleen de buitenkant, in de staat van ca. 2022-2024.

- `model/Wilhelminakazerne.FCStd` – mm; x = langs de straatgevel naar het noordwesten, y = het gebouw in, z = 0 = maaiveld voor de deur (NAP + 11,4 m), oorsprong = midden van de straatgevel.
- `scripts/`: `bouw.sh`, `inkleuren.py`, `renders.sh`, `controle_hoogte.py`; `scripts/lokaal/teruggerekend.py` en `meet.py` = het terugrekenen van gevelmaten uit twee foto's.

## Bronnen
- [Jeugdcanon: Wilhelminakazerne oud en nieuw](https://www.jeugdcanon.nl/item/wilhelminakazerne-oud-nieuw/) (geschiedenis, ansichtkaart van ca. 1910 met de zijgevel)
- [ZuidWest Update](https://www.zuidwestupdate.nl/nieuws/onderwijs-ckb-mogelijk-ondergebracht-bij-bergse-scholen-ckb-pand-interessant-voor-t-rijks/) en [Uitagenda](https://www.uitagenda.nl/locaties/ckb-bergen-op-zoom) (gevelfoto's), [CKB](https://www.ckboz.nl/over-ckb)
- PDOK: laserhoogte (AHN), BAG en luchtfoto's 2021-2024

## Maten
- Omtrek uit de BAG. Nokken en dakvlakken uit de laserhoogte: per dakvlak ligt het verschil in het midden tussen -0,10 en +0,26 m.
- Vensters, banden, kroonlijst en dakkapel van de straatgevel uit twee foto's teruggerekend, ca. ± 0,1 m.

## Aangenomen
- De rechterzijgevel is gelijk aan de linker, die van de ansichtkaart komt.
- De achterkant volgt uit schuine luchtfoto's: de indeling van de vensters, de stalen galerij met trap en het hoge liftblok zijn vereenvoudigd.
- Het maaiveld is vlak getekend; in het echt loopt de straat ruim een meter op naar het noordwesten.

## Licentie
[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.nl): vrij te gebruiken en aan te passen met naamsvermelding (*nelleke-3d-modelleke*), niet commercieel. Gemaakt met hulp van Claude.

Uitgezonderd zijn gegevens van anderen, die hun eigen voorwaarden houden: hoogtekaart AHN en BAG (open data), luchtfoto's van Beeldmateriaal.nl via PDOK (CC BY 4.0, uitsnede) en buurpanden 3DBAG (CC BY 4.0, 3D geoinformation / 3DGI).

De foto's in `referentie/` zijn niet opgenomen, omdat de rechten bij de makers liggen.

## Bijwerken
Het FreeCAD-bestand in `model/` is de bron. Na een push leest GitHub het opnieuw in en werkt het de [pagina op de site](https://nelleke-3d-modelleke.github.io/wilhelminakazerne/) bij, met de 3D-weergave. De beelden in `renders/` maak je zelf opnieuw met de [tooling](https://github.com/nelleke-3d-modelleke/tooling) (`scene`, daarna `render` of `renders`); FreeCAD en Blender zitten daarin. Let op: `bouw` maakt het model opnieuw uit de scripts en overschrijft wijzigingen die met de hand in FreeCAD zijn gedaan.
