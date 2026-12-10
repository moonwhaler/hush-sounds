# Hush sound packs

Sound packs for [Hush](https://github.com/moonwhaler/hush). Hush lists the packs in `index.json` on its packs
screen (My sounds → Browse sound packs) and installs them from the releases of this repository.

| Pack | Sounds |
| --- | --- |
| Rain and thunder | Summer thunderstorm, Light rain in the woods, Rain on a window, Rain on leaves, Rain on a tent, Rain on a street, Passing thunder |
| Waves, rivers and waterfalls | Waves on a fjord, Pebble beach, River weir, Mountain river, Waterfall, Shower, Frozen lake |
| Birds, insects and fire | Morning birds, Evening forest, Pond at dusk, Cicadas, Campfire, Spring birds, Winter forest, Forest walk |
| Indoors | Grandfather clock, Wall clock, Pendulum clock, Kitchen clock, Mantel clock, Alarm clock, Longcase clock, Small clock, Living room clock, Heartbeat, Fireplace, Pencil on paper, Fan, Washing machine, Cat purring, Train carriage, City street at night |
| Wind | Gentle breeze, Howling wind, Storm wind, Storm in the trees, Wind in reeds, Wind at the window, Mountain wind, Desert cliff, Wind in a birch, Wind in pines, Wind chimes |

All sounds are field recordings from [Wikimedia Commons](https://commons.wikimedia.org/) and
[Freesound](https://freesound.org/) in the public domain or under CC0 1.0, CC BY 3.0 or CC BY 4.0. Each pack is a
`.hushpack` file: a zip archive with `manifest.json` and Opus loops cut from the recordings, trimmed, looped and
normalised in loudness; the recordings are otherwise unchanged. Hush shows the credits of every sound in its info sheet and on the About screen.

## Building

Requires Python 3.11 or later, ffmpeg with libopus and a checkout of the Hush app repository.

```sh
python3 fetch.py                       # downloads the Wikimedia Commons recordings in sources.json into cache/
python3 build.py ../hush              # writes build/<id>-<version>.hushpack and index.json
```

The Freesound recordings are downloaded by hand from the pages in the credits, while logged in to Freesound, and
stored in `cache/` under the file names their `pack.toml` uses (`fs_<id>_<name>`, without metadata). Pendulum clock,
Kitchen clock, Mantel clock, Alarm clock, Fan, Washing machine, Cat purring, Gentle breeze, Howling wind, Storm wind,
Storm in the trees, Wind in reeds, Wind at the window, Mountain wind and Desert cliff use Freesound's high-quality MP3
previews; the other Freesound recordings use the original files.

`packs/<id>/pack.toml` describes a pack in the format of the app's `tools/sounds/README.md`, with names and
descriptions in English and German. Every pack is
published as a release tagged `<id>-v<version>` with `<id>-<version>.hushpack` as its asset; `index.json` points
to these assets and holds their SHA-256. A new version of a pack needs a higher `version` in its `pack.toml`, a new
release and the rebuilt `index.json`.

## Credits

| Pack | Sound | Recording | Author | License |
| --- | --- | --- | --- | --- |
| Rain and thunder | Summer thunderstorm | [Thunderstorm after hot summer day 17 minutes 01 of 04](https://commons.wikimedia.org/wiki/File%3AThunderstorm_after_hot_summer_day_17_minutes_01_of_04.ogg) | stephan | Public domain |
| Rain and thunder | Light rain in the woods | [Light Rain Distant Thunder July 5th 2016](https://commons.wikimedia.org/wiki/File%3ALight_Rain_Distant_Thunder_July_5th_2016.wav) | kvgarlic | CC0 1.0 |
| Rain and thunder | Rain on a window | [Rain against the window](https://commons.wikimedia.org/wiki/File%3ARain_against_the_window.ogg) | cori | Public domain |
| Rain and thunder | Rain on leaves | [Rain on leaves (Gravity Sound)](https://commons.wikimedia.org/wiki/File%3ARain_on_leaves_(Gravity_Sound).wav) | Gravity Sound | CC BY 4.0 |
| Rain and thunder | Rain on a tent | [Regen in de tent - SoundCloud - luc de bruijn](https://commons.wikimedia.org/wiki/File%3ARegen_in_de_tent_-_SoundCloud_-_luc_de_bruijn.ogg) | luc de bruijn | CC BY 3.0 |
| Rain and thunder | Rain on a street | [Uetersen Regen und Gewitter 01](https://commons.wikimedia.org/wiki/File%3AUetersen_Regen_und_Gewitter_01.ogg) | Huhu Uet | CC BY 3.0 |
| Waves, rivers and waterfalls | Waves on a fjord | [Oceanwavescrushing](https://commons.wikimedia.org/wiki/File%3AOceanwavescrushing.ogg) | Luftrum | CC BY 3.0 |
| Waves, rivers and waterfalls | Pebble beach | [On a pebble beach](https://commons.wikimedia.org/wiki/File%3AOn_a_pebble_beach.ogg) | earthcalling | Public domain |
| Waves, rivers and waterfalls | River weir | [Vojníkov, 3. jez, středa](https://commons.wikimedia.org/wiki/File%3AVojn%C3%ADkov%2C_3._jez%2C_st%C5%99eda.ogg) | Juandev | Public domain |
| Waves, rivers and waterfalls | Mountain river | [Río Paria en Nueva Florida](https://commons.wikimedia.org/wiki/File%3AR%C3%ADo_Paria_en_Nueva_Florida.wav) | Huandy Laguna Ibarra | CC BY 4.0 |
| Waves, rivers and waterfalls | Shower | [Shower Sound Ambience](https://commons.wikimedia.org/wiki/File%3AShower_Sound_Ambience.ogg) | Wilfredo Rodríguez (Wilfredor) | CC0 1.0 |
| Birds, insects and fire | Morning birds | [Réveil des oiseaux](https://commons.wikimedia.org/wiki/File%3AR%C3%A9veil_des_oiseaux.ogg) | Joseph Sardin | CC0 1.0 |
| Birds, insects and fire | Evening forest | [Waidachswald Oberschefflenz Abend 20250616 2005](https://commons.wikimedia.org/wiki/File%3AWaidachswald_Oberschefflenz_Abend_20250616_2005.ogg) | Evillan | CC0 1.0 |
| Birds, insects and fire | Pond at dusk | [Nature sounds ambience in a Dordogne pond](https://commons.wikimedia.org/wiki/File%3ANature_sounds_ambience_in_a_Dordogne_pond.ogg) | Glaneur de sons | CC BY 3.0 |
| Birds, insects and fire | Cicadas | [Cicada 20200619](https://commons.wikimedia.org/wiki/File%3ACicada_20200619.wav) | Shyamal | CC0 1.0 |
| Birds, insects and fire | Campfire | [Campfire sound ambience](https://commons.wikimedia.org/wiki/File%3ACampfire_sound_ambience.ogg) | Glaneur de sons | CC BY 3.0 |
| Indoors | Grandfather clock | [223959 klankbeeld pendulum-slow-ten-o-clock](https://commons.wikimedia.org/wiki/File%3A223959_klankbeeld_pendulum-slow-ten-o-clock.wav) | klankbeeld | CC BY 4.0 |
| Indoors | Wall clock | [WWS Wallclockwithweightticking](https://commons.wikimedia.org/wiki/File%3AWWS_Wallclockwithweightticking.ogg) | Work With Sounds / Technical Museum of Slovenia | CC BY 4.0 |
| Waves, rivers and waterfalls | Waterfall | [Waterfall](https://freesound.org/people/saralana/sounds/559203/) | saralana | CC0 1.0 |
| Wind | Wind in a birch | [wind in tree white birch 01.wav](https://freesound.org/people/klankbeeld/sounds/131032/) | klankbeeld | CC BY 4.0 |
| Indoors | Fan | [Electric Fan 01](https://freesound.org/people/unfa/sounds/170870/) | unfa | CC0 1.0 |
| Indoors | Washing machine | [washing machine washing 1](https://freesound.org/people/Ama_Dis/sounds/156397/) | Ama_Dis | CC BY 4.0 |
| Indoors | Cat purring | [Cat purring .wav](https://freesound.org/people/pickleparade/sounds/262955/) | pickleparade | CC0 1.0 |
| Indoors | Train carriage | [Train interior ambiance](https://freesound.org/people/VlatkoBlazek/sounds/322885/) | VlatkoBlazek | CC BY 4.0 |
| Indoors | Pendulum clock | [Old pendulum clock.wav](https://freesound.org/people/Martineerok/sounds/164080/) | Martineerok | CC0 1.0 |
| Indoors | Kitchen clock | [Kitchen Wall Clock Ticking 2](https://freesound.org/people/giddster/sounds/434841/) | giddster | CC0 1.0 |
| Indoors | Mantel clock | [Antique Mantel Clock Ticking](https://freesound.org/people/Slats2U/sounds/788501/) | Slats2U | CC BY 4.0 |
| Indoors | Alarm clock | [Mechanical alarm clock is ticking (SLAVA).wav](https://freesound.org/people/ST303/sounds/171043/) | ST303 | CC0 1.0 |
| Indoors | Longcase clock | [Ominous Grandfather Clock Pendulum Ticking](https://freesound.org/people/brktkrgll/sounds/856170/) | brktkrgll | CC0 1.0 |
| Wind | Gentle breeze | [a gentle breeze, wind 3](https://freesound.org/people/mario1298/sounds/181252/) | mario1298 | CC0 1.0 |
| Wind | Howling wind | [howling wind.WAV](https://freesound.org/people/inchadney/sounds/72762/) | inchadney | CC BY 4.0 |
| Wind | Storm wind | [Storm wind.wav](https://freesound.org/people/juskiddink/sounds/136287/) | juskiddink | CC BY 4.0 |
| Wind | Storm in the trees | [storm wind in trees 1638 160221_0857.wav](https://freesound.org/people/klankbeeld/sounds/665174/) | klankbeeld | CC BY 4.0 |
| Wind | Wind in reeds | [reed-grass in wind 07 151011_0818.wav](https://freesound.org/people/klankbeeld/sounds/331999/) | klankbeeld | CC BY 4.0 |
| Wind | Wind at the window | [wind whistle kitchen window whiny low2 different angle.flac](https://freesound.org/people/kyles/sounds/452530/) | kyles | CC0 1.0 |
| Wind | Mountain wind | [Doi bo ambi 02 wind up mountain.wav](https://freesound.org/people/fundamental_harmonics/sounds/437514/) | fundamental_harmonics | CC BY 4.0 |
| Wind | Desert cliff | [Post vibrating in the wind, on the top of the cliff (Desert of Chile)](https://freesound.org/people/felix.blume/sounds/147588/) | felix.blume | CC0 1.0 |
| Birds, insects and fire | Spring birds | [Birds Singing 03.wav](https://freesound.org/people/DCPoke/sounds/387978/) | DCPoke | CC0 1.0 |
| Birds, insects and fire | Winter forest | [forest_ambience_copake_winter_1.aif](https://freesound.org/people/markb/sounds/95403/) | markb | CC BY 4.0 |
| Birds, insects and fire | Forest walk | [Walking_In_The_Forest](https://freesound.org/people/nathanaelsams/sounds/162620/) | nathanaelsams | CC0 1.0 |
| Rain and thunder | Passing thunder | [Rain and Thunder 4](https://freesound.org/people/FlatHill/sounds/237729/) | FlatHill | CC0 1.0 |
| Waves, rivers and waterfalls | Frozen lake | [Lake Wars_extract.aif](https://freesound.org/people/Angel_Perez_Grandi/sounds/47201/) | Angel_Perez_Grandi | CC BY 4.0 |
| Indoors | Small clock | [Ticking Clock, A.wav](https://freesound.org/people/InspectorJ/sounds/343130/) | InspectorJ | CC BY 4.0 |
| Indoors | Living room clock | [Wall Clock Ticking.wav](https://freesound.org/people/straget/sounds/405423/) | straget | CC BY 4.0 |
| Indoors | Heartbeat | [Heart Beat](https://freesound.org/people/thenudo/sounds/146765/) | thenudo | CC0 1.0 |
| Indoors | Fireplace | [FIREPLACE](https://freesound.org/people/leosalom/sounds/234288/) | leosalom | CC BY 3.0 |
| Indoors | Pencil on paper | [Pencil, Writing, Close, A.wav](https://freesound.org/people/InspectorJ/sounds/398271/) | InspectorJ | CC BY 4.0 |
| Indoors | City street at night | [Ambience, London Street, A.wav](https://freesound.org/people/InspectorJ/sounds/398159/) | InspectorJ | CC BY 4.0 |
| Wind | Wind in pines | [Wind 2.mp3](https://freesound.org/people/FunWithSound/sounds/390740/) | FunWithSound | CC0 1.0 |
| Wind | Wind chimes | [Wind Chimes, A.wav](https://freesound.org/people/InspectorJ/sounds/353194/) | InspectorJ | CC BY 4.0 |

The scripts and pack descriptions in this repository are released under CC0 1.0.
