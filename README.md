<p align="center">
  <img src="src/loader/resources/logo.png" alt="Linux Loader Logo">
</p>

# Linux Loader

This project is an evolved version of Lindbergh Loader. The main goal is to run all the SEGA Lindbergh games in Linux and Windows plus, in the future, other Arcade systems such as Namco N2 / ES1 and Raw Thrills.

## 📚 Documentation

For detailed information on configuration and controls, please see the following guides:

- [**🚀 Linux Guide**](docs/guide-linux.md): Information on supported games, known issues, and general configuration for Linux.
- [**🎮 Windows Guide**](docs/guide-windows.md): Information on supported games, known issues, and general configuration for Windows.
- [**🎮 Controls Guide**](docs/Controls-Guide.md): A detailed guide on how to customize your controls using the `controls.ini` file.

If you'd like to support the development work of this loader, see early development builds or get support from the authors please consider [becoming a patreon here](https://www.patreon.com/c/LinuxLoader).

If you need any help please ask the community in the [arcade community discord](https://arcade.community). Please only submit issues if they are bugs with the software, ask in the arcade community discord if you're not sure if it's a bug or you're not setting something up properly!

## Building & Running

### Linux

In order to build the loader in Linux you will need to run the following commands. We recommend Ubuntu 22.04 LTS, but it will run in almost any modern distro using the AppImage.  
Please note other dependencies might be required to run games (see the [guide](docs/guide-linux.md)).


```shell
git clone git@github.com:lindbergh-loader/linuxloader.git
cd linuxloader
./scripts/appimage/install-packages.sh
./scripts/appimage/build-deps.sh
make linux
```

This loader in Linux will need access to the input devices and serial devices on your computer. You should add your user account to the following groups and then _restart your computer_.

```shell
sudo usermod -a -G dialout,input $USER
```

Then you can copy the contents of the build-linux directory to any folder you want and run `./linuxloader -g /path/to/your/game` for the game, or `./linuxloader -g /path/to/your/game -t` for test mode. Please note you might need to set the game executable as "executable" using `chmod +x`.
Or run `./linuxloader --help` to see the available options.

Example:
```shell
cp -a build-linux/* /home/<user>/emulators/linuxloader
cd /home/<user>/emulators/linuxloader
./linuxloader -g /path/to/your/game 
```

### Windows

To build this project in Windows you can use the following script.

```shell
.\scripts\windows\windows-build.bat
```
The script will download Msys, install the required packages and compile the project. After this it will create a .exe file in the build-win32 directory. You can copy this file along with all the required.dll files to any folder you want and run it.

#### Windows with MSVC (Visual Studio)

The project also builds with MSVC (Visual Studio 2022 or 2026 with the "Desktop development with C++" workload). SDL3, SDL3_ttf, SDL3_image and FAudio are fetched and built statically by vcpkg from `vcpkg.json` (Visual Studio ships vcpkg). From a "Developer PowerShell for VS" (which sets `VCPKG_ROOT`):

```shell
cmake --preset msvc-x86
cmake --build --preset msvc-x86-release
```

The executable is created in `build-msvc\Release`. You can also open the folder in Visual Studio and pick the `msvc-x86` preset. Copy the `libs/win32/ll-deps` folder next to it, as for the MinGW build, including `libgcc_s_dw2-1.dll` from an i686 MinGW toolchain (games import `libgcc_s.so` through it).


If you'd like to change game settings, you can create a file named `linuxloader.ini` in the same directory as the game executable and copy the default configuration file to it. For example:

```shell
./linuxloader --create config /path/to/your/game-folder
```

Please take a look at the configuration options, supported games and known issues in the [guide](docs/guide-windows.md).


***NOTE*** For configuration files, check the corresponding guide for the operating system you're using: [Linux](docs/guide-linux.md) or [Windows](docs/guide-windows.md).

## Linking cabinets (FFB Edition, Windows)

Each cabinet is a PC running its own `linuxloader.exe`, on the same local network as the others, with its own write
folder (`--write-dir` or `[Paths] WRITE_DIR`) holding that cabinet's game settings. The Windows firewall must let
`linuxloader.exe` in (or be off on that network). The settings below go in the `[Network]` section of `linuxloader.ini`,
or on the command line as `--set Network.KEY=value`.

### The keys

| Key | What it is |
|:--|:--|
| `ENABLE_NETWORK_PATCHES` | `true` for any link: the games' own addresses are replaced by the keys below. |
| `LINK_ID` | This cabinet's number in the link, 1 for the first. Written into the game's own settings before it starts, as its test menu would (see the table). `0` (default) leaves them as they are. |
| `LINK_CABINETS` | How many cabinets are started for this link, written likewise where the game keeps such a number. Always the number of cabinets that actually run, never the game's maximum. `0` leaves it. |
| `OR2_IPADDRESS`, `OR2_NETMASK` | OutRun 2: this cabinet's address and its network's mask. |
| `SRTV_IPADDRESS` | SEGA Race TV: this cabinet's address. |
| `IP_CAB1` … `IP_CAB4` | Hummer, R-Tuned, Nirin: the cabinets' addresses in cabinet order, the same list on every cabinet. Unused ones must be free addresses (no PC's). |
| `ID_IP_SEAT_1`, `ID_IP_SEAT_2` | Initial D 4 Export and 5 Export: the two seats of this cabinet's pair, the same on both seats. |
| `LOCAL_LINK_ADDRESS` | A link of several copies on one PC: this copy's address, `127.0.0.2` for the first, `127.0.0.3` for the second… (up to `127.0.0.9`); each copy has its own folder, `linuxloader.ini` and write folder, and the address keys above list the copies' addresses. Empty for a cabinet on a network. |

### The games

| Game | Cabinets | Address keys | `LINK_ID` sets | `LINK_CABINETS` sets |
|:--|:--|:--|:--|:--|
| OutRun 2 SP SDX | up to 4 | `OR2_IPADDRESS` (addresses in LINK ID order: .4, .5, .6…) | LINK ID | TOTAL MACHINE |
| Hummer Extreme | up to 4 | `IP_CAB1`–`4` | LINK ID | TOTAL MACHINE |
| SEGA Race TV | up to 4 | `SRTV_IPADDRESS` | CABINET ID (1 = MAIN, exactly one) | — |
| Initial D 4 Export, 5 Export | pairs of 2 seats | `ID_IP_SEAT_1`/`2` | seat (1 and 2 a pair, 3 and 4 another) | — |
| R-Tuned | up to 4 | `IP_CAB1`–`4` | LINK ID | number of cabinets |
| Dead Heat, Maximum Heat 3D | up to 4 | none | PCB ID | TOTAL MACHINES |
| Dead Heat Riders | up to 4 | none | PCB ID | — (stays 4) |
| Wangan Midnight Maximum Tune 3, 3DX+ | up to 4 | none | PcbId | TotalMachine |
| Nirin | up to 4 | `IP_CAB1`–`4` | PCB_ID | — |
| Gaelco Championship Tuning Race | up to 4 | none | link mode | — |
| Ring Riders | up to 4 | none | — (the cabinets are ordered by their addresses) | — |
| Tokyo Cop | 2 | none | link mode (1 master, 2 slave) | — |
| Cruis'n Blast | up to 8 | none | machine ID | Network On (more than 1) |

The game's settings file must already exist in the write folder (its test menu saved once): otherwise the log says "has no
… settings yet" and nothing is written. Each write shows as a `Link: … written to …` line in the log. Settings the game
has but the loader does not write (OutRun 2's GROUP, the Namco games' NET GROUP, Tokyo Cop's master address…) stay those
of the test menu: set them once, the same on every cabinet.

### Example: two cabinets, 192.168.1.4 and 192.168.1.5

Cabinet 1:

```ini
[Network]
ENABLE_NETWORK_PATCHES = true
LINK_ID = 1
LINK_CABINETS = 2
OR2_IPADDRESS = "192.168.1.4"
OR2_NETMASK = "255.255.255.0"
SRTV_IPADDRESS = "192.168.1.4"
IP_CAB1 = "192.168.1.4"
IP_CAB2 = "192.168.1.5"
IP_CAB3 = "192.168.1.250"
IP_CAB4 = "192.168.1.251"
ID_IP_SEAT_1 = "192.168.1.4"
ID_IP_SEAT_2 = "192.168.1.5"
```

Cabinet 2: the same with `LINK_ID = 2`, and `OR2_IPADDRESS` and `SRTV_IPADDRESS` = `"192.168.1.5"`. With four cabinets
(.4 to .7): `LINK_CABINETS = 4`, `IP_CAB3`/`IP_CAB4` = .6/.7, and cabinets 3 and 4 a second Initial D pair
(`ID_IP_SEAT_1`/`2` = .6/.7 on those two).

### Good to know

- OutRun 2 waits forever when its TOTAL MACHINE is above the cabinets running (R-Tuned most likely too): keep
  `LINK_CABINETS` exact. The Namco games wait at start (about 60 s, 300 s for Maximum Tune 3DX+), then link the cabinets
  present.
- Maximum Tune and Cruis'n Blast take the PC's address from the network card that carries Windows' route to the Internet:
  it must be the cabinets' network.
- Cruis'n Blast between PCs uses UDP 46500 and 46516–46547.
- Every game's details (where each number lives, checksums, what each game does): `docs/Link-Cabinets.md` in the source.

## License

<p xmlns:cc="http://creativecommons.org/ns#" xmlns:dct="http://purl.org/dc/terms/"><a property="dct:title" rel="cc:attributionURL" href="https://github.com/lindbergh-loader/">Linux Loader</a> by <a rel="cc:attributionURL dct:creator" property="cc:attributionName" href="https://github.com/lindbergh-loader/">Linux Loader Development Team</a> is licensed under <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/?ref=chooser-v1" target="_blank" rel="license noopener noreferrer" style="display:inline-block;">Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International<img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/cc.svg?ref=chooser-v1" alt=""><img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/by.svg?ref=chooser-v1" alt=""><img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/nc.svg?ref=chooser-v1" alt=""><img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/sa.svg?ref=chooser-v1" alt=""></a></p>

Our project is open source, and our primary goal is to preserve and maintain arcade machines, ensuring they continue to operate in arcades. We encourage individuals to use the information provided for their own open source projects and contribute to the development of the loader to improve it for the benefit of the community. However, we do not permit the use of any of our code in pay-to-play/subscription/commercial ventures without prior consent from the Linux Loader Development Team. If we become aware of any such use, we reserve the right to take legal action.

## References and libraries

This project has been built using the following libraries:

- [minhook](https://github.com/TsudaKageTora/minhook)
- [libxdiff](http://www.xmailserver.org/xdiff-lib.html)
- [ELFIO](https://github.com/serge1/ELFIO)
- [SDL3](https://github.com/libsdl-org/SDL)
- [glad](https://github.com/Dav1dde/glad)
- [FAudio](https://github.com/faudio/faudio)

## Thanks

This project has been built by referencing various earlier projects and would like to extend it's thanks to everyone that has contributed to the Arcade Scene.

## Takedown Notices

The Linux Loader Development Team respects intellectual property rights and is committed to ensuring that no copyrighted material is shared without proper authorization. If you believe that we are infringing on your intellectual property or have any concerns regarding our activities, please contact us in the [arcade community discord](https://arcade.community). We are more than happy to address any issues and discuss them further.
