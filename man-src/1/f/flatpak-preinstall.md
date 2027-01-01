---
title: "flatpak-preinstall(1)"
name: "flatpak-preinstall"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-preinstall/"
description: "flatpak-preinstall – Install flatpaks that are part of the operating system"
---

<p>flatpak-preinstall – Install flatpaks that are part of the operating system</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak preinstall [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p>This command manages flatpaks that are part of the operating system. If no options are given, running <b>flatpak preinstall</b> will synchronize (install and remove) flatpaks to match the set that the OS vendor has chosen.</p>
<p>Preinstalled flatpaks are defined by dropping .preinstall files into the directories /usr/share/flatpak/preinstall.d/ and /etc/flatpak/preinstall.d/. The OS runs <b>flatpak preinstall -y</b> (or its GUI equivalent) on system startup, which then does the actual installation.</p>
<p>This system allows the OS vendor to define the list of flatpaks that are installed together with the OS, and also makes it possible for the OS vendor to make changes to the list in the future, which is then applied once <b>flatpak preinstall</b> is run next time. Users can opt out of preinstalled flatpaks by simply uninstalling them, at which point they won't get automatically reinstalled again.</p> <h2>FILE FORMAT</h2>
<p>The .preinstall file is using the same .ini file format that is used for systemd unit files or application .desktop files.</p> <h3>[Flatpak Preinstall NAME]</h3>
<p>The NAME is the fully qualified name of the runtime or application. All the information for a single runtime or application is contained in one [Flatpak Preinstall NAME] group. Multiple groups can be defined in a single file.</p>
<p>The following keys can be present in this group:</p>
<p><b>Install</b> (boolean)</p>
<p>Whether this group should be installed. If this key is not specified, the group will be installed.</p>
<p><b>Branch</b> (string)</p>
<p>The name of the branch from which to install the application or runtime. If this key is not specified, the &quot;master&quot; branch is used.</p>
<p><b>IsRuntime</b> (boolean)</p>
<p>Whether this group refers to a runtime. If this key is not specified, the group is assumed to refer to an application.</p>
<p><b>CollectionID</b> (string)</p>
<p>The collection ID of the remote to use, if it has one.</p> <h2>EXAMPLE</h2> <pre>[Flatpak Preinstall org.gnome.Loupe]
Branch=stable
IsRuntime=false</pre> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>--reinstall</b></p>
<p>Uninstall first if already installed.</p>
<p><b>-u</b>, <b>--user</b></p>
<p>Install the application or runtime in a per-user installation.</p>
<p><b>--system</b></p>
<p>Install the application or runtime in the default system-wide installation.</p>
<p><b>--installation=NAME</b></p>
<p>Install the application or runtime in a system-wide installation specified by NAME among those defined in /etc/flatpak/installations.d/. Using <b>--installation=default</b> is equivalent to using <b>--system</b>.</p>
<p><b>--no-deploy</b></p>
<p>Download the latest version, but don't deploy it.</p>
<p><b>--no-pull</b></p>
<p>Don't download the latest version, deploy whatever is locally available.</p>
<p><b>--no-related</b></p>
<p>Don't download related extensions, such as the locale data.</p>
<p><b>--no-deps</b></p>
<p>Don't verify runtime dependencies when installing.</p>
<p><b>--sideload-repo=PATH</b></p>
<p>Adds an extra local ostree repo as a source for installation. This is equivalent to using the sideload-repos directories (see <b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1)), but can be done on a per-command basis. Any path added here is used in addition to ones in those directories.</p>
<p><b>--include-sdk</b></p>
<p>For each app being installed, also installs the SDK that was used to build it. Implies <b>--or-update</b>; incompatible with <b>--no-deps</b>.</p>
<p><b>--include-debug</b></p>
<p>For each ref being installed, as well as all dependencies, also installs its debug info. Implies <b>--or-update</b>; incompatible with <b>--no-deps</b>.</p>
<p><b>-y</b>, <b>--assumeyes</b></p>
<p>Automatically answer yes to all questions (or pick the most prioritized answer). This is useful for automation.</p>
<p><b>--noninteractive</b></p>
<p>Produce minimal output and avoid most questions. This is suitable for use in non-interactive situations, e.g. in a build script.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p> <h2>EXAMPLES</h2>
<p><b>$ flatpak preinstall</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1),</p>
