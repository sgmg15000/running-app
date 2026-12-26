import sys,pathlib
here=pathlib.Path(__file__).parent;d=pathlib.Path(sys.argv[1])
s=(here/'app.html').read_text()
s=s.replace('/*LEAFLET_CSS*/',(d/'leaflet.css').read_text()).replace('/*LEAFLET_JS*/',(d/'leaflet.js').read_text().replace('//# sourceMappingURL=leaflet.js.map',''))
(here.parent/'index.html').write_text(s)
