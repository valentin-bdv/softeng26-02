# Development Globe — softeng26-02

Semester project for the course *Software Engineering* (NTUA, School of Electrical and Computer Engineering, 2026-2027), team **softeng26-02**.

**Development Globe** is an interactive world map that shows how countries have evolved over the last 50 years. The user picks an indicator (life expectancy, GDP per capita, CO₂ emissions...) and a year, plays the years as an animation, opens a country profile, compares countries and builds a custom index by weighting several indicators.

The application is built twice, with the same features:

- **Layered architecture:** backend, REST API, CLI calling the API, one responsive web frontend (desktop and smartphone).
- **MVC architecture:** backend (Model and Controller), REST API, two separate web Views (desktop and smartphone).

## Data sources

| Source | Content | Access |
|---|---|---|
| [World Bank Indicators API v2](https://datahelpdesk.worldbank.org/knowledgebase/articles/889392) | Yearly time series per country | REST API, JSON |
| [GISCO Countries (Eurostat)](https://ec.europa.eu/eurostat/web/gisco/geodata/administrative-units/countries) | Country boundaries, release 2024, 1:20M, EPSG:4326 | GeoJSON |

Both sources are joined on the ISO3 country code.

## Use cases

| ID | Use case |
|---|---|
| UC1 | Display the world map for one indicator and one year |
| UC2 | Animate the evolution of an indicator over time |
| UC3 | View a country profile |
| UC4 | Compare several countries |
| UC5 | Create a custom index and get the country ranking |
| UC6 | Export data as CSV or JSON |
| UC7 | Administer the data import and update |

## Team

| Member | GitHub |
|---|---|
| Anthony | [4nthony-7](https://github.com/4nthony-7) |
| Edrik | [edrikbsm](https://github.com/edrikbsm) |
| Jonah | [JVS160](https://github.com/JVS160) |
| Jules | [Jacques100-54](https://github.com/Jacques100-54) |
| Valentin | [valentin-bdv](https://github.com/valentin-bdv) |
| William | [WilouCoding](https://github.com/WilouCoding) |

Project management: GitHub Projects board **Development Globe**, one milestone per submission.

## Repository structure

```
documentation/
├── requirements/        SRS (srs-softeng26-02.md)
├── diagram-as-code/
│   ├── layered/         every PlantUML diagram, layered version
│   └── mvc/             every PlantUML diagram, MVC version
├── visual-paradigm/     unified UML models (.vpp)
└── apis/                OpenAPI specifications
layered/                 backend, cli, frontend, data, testing
mvc/                     backend, frontend, data, testing
```

## Submission 1 (30/11/2026)

- **SRS:** [documentation/requirements/srs-softeng26-02.md](documentation/requirements/srs-softeng26-02.md)
- **Diagrams** (PlantUML, each in [layered](documentation/diagram-as-code/layered) and [mvc](documentation/diagram-as-code/mvc)):
  - conceptual data model: `softeng26-02-data-conceptual.puml`
  - activity diagrams: `softeng26-02-uc01-activity.puml` to `softeng26-02-uc07-activity.puml`
  - state diagrams: `softeng26-02-uc02-state.puml`, `softeng26-02-state-custom-index.puml`, `softeng26-02-state-import-job.puml`

Each `.puml` file is the source; the `.svg` next to it is generated from it. To check the diagrams and regenerate the SVGs (requires `plantuml`):

```bash
python3 documentation/diagram-as-code/check_diagrams.py --render
```

## Final submission (10/01/2027)

Class, API, component and deployment diagrams, Visual Paradigm models, backends, data dump, REST API and its documentation, CLI, frontends and tests, for both architectures.
