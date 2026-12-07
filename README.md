# Hush sound packs

Sound packs for [Hush](https://github.com/moonwhaler/hush). Hush lists the packs in `index.json` on its packs
screen (My sounds → Browse sound packs) and installs them from the releases of this repository.

| Pack | Sounds |
| --- | --- |
| Rain and thunder | Summer thunderstorm, Light rain in the woods, Rain on a window, Rain on leaves, Rain on a tent, Rain on a street |
| Waves, rivers and waterfalls | Waves on a fjord, Pebble beach, River weir, Mountain river, Waterfall, Shower |
| Birds, insects and fire | Morning birds, Evening forest, Wind in a birch, Pond at dusk, Cicadas, Campfire |
| Indoors | Grandfather clock, Wall clock, Fan, Washing machine, Cat purring, Train carriage |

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
stored in `cache/` under the file names their `pack.toml` uses (`fs_<id>_<name>`, without metadata). The files of
Fan, Washing machine and Cat purring are Freesound's high-quality MP3 previews.

`packs/<id>/pack.toml` describes a pack in the format of the app's `tools/sounds/README.md`. Every pack is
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
| Birds, insects and fire | Wind in a birch | [wind in tree white birch 01.wav](https://freesound.org/people/klankbeeld/sounds/131032/) | klankbeeld | CC BY 4.0 |
| Indoors | Fan | [Electric Fan 01](https://freesound.org/people/unfa/sounds/170870/) | unfa | CC0 1.0 |
| Indoors | Washing machine | [washing machine washing 1](https://freesound.org/people/Ama_Dis/sounds/156397/) | Ama_Dis | CC BY 4.0 |
| Indoors | Cat purring | [Cat purring .wav](https://freesound.org/people/pickleparade/sounds/262955/) | pickleparade | CC0 1.0 |
| Indoors | Train carriage | [Train interior ambiance](https://freesound.org/people/VlatkoBlazek/sounds/322885/) | VlatkoBlazek | CC BY 4.0 |

The scripts and pack descriptions in this repository are released under CC0 1.0.
