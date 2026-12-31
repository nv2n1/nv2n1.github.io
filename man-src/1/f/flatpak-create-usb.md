---

title: "flatpak-create-usb(1)"
name: "flatpak-create-usb"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-create-usb/"
description: "flatpak-create-usb – Copy apps and/or runtimes onto removable media."
---

<p>flatpak-create-usb – Copy apps and/or runtimes onto removable media.</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak create-usb [OPTION...] MOUNT-PATH REF...</code></pre><h2>DESCRIPTION</h2>
<p>Copies the specified apps and/or runtimes REFs onto the removable media mounted at MOUNT-PATH, along with all the dependencies and metadata needed for installing them. This is one way of transferring flatpaks between computers that doesn't require an Internet connection. After using this command, the USB drive can be connected to another computer which already has the relevant remote(s) configured, and Flatpak will install or update from the drive offline (see below). If online, the drive will be used as a cache, meaning some objects will be pulled from it and others from the Internet. For this process to work a collection ID must be configured on the relevant remotes on both the source and destination computers, and on the remote server.</p>
<p>On the destination computer one can install from the USB (or any mounted filesystem) using the <b>--sideload-repo</b> option with <b>flatpak install</b>. It's also possible to configure sideload paths using symlinks; see <b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1). Flatpak also includes systemd units to automatically sideload from hot-plugged USB drives, but these may or may not be enabled depending on your Linux distribution.</p>
<p>Each REF argument is a full or partial identifier in the flatpak ref format, which looks like &quot;(app|runtime)/ID/ARCH/BRANCH&quot;. All elements except ID are optional and can be left out, including the slashes, so most of the time you need only specify ID. Any part left out will be matched against what is installed, and if there are multiple matches an error message will list the alternatives.</p>
<p>By default this looks for both installed apps and runtimes with the given REF, but you can limit this by using the <b>--app</b> or <b>--runtime</b> option.</p>
<p>All REFs must be in the same installation (user, system, or other). Otherwise it's ambiguous which repository metadata refs to put on the USB drive.</p>
<p>By default <b>flatpak create-usb</b> uses .ostree/repo as the destination directory under MOUNT-PATH but if you specify another location using <b>--destination-repo</b> a symbolic link will be created for you in .ostree/repos.d. This ensures that either way the repository will be found by flatpak (and other consumers of libostree) for install/update operations.</p>
<p>Unless overridden with the <b>--system</b>, <b>--user</b>, or <b>--installation</b> options, this command searches both the system-wide installation and the per-user one for REF and errors out if it exists in more than one.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>-u</b>, <b>--user</b></p>
<p>Copy refs from the per-user installation.</p>
<p><b>--system</b></p>
<p>Copy refs from the default system-wide installation.</p>
<p><b>--installation=NAME</b></p>
<p>Copy refs from a system-wide installation specified by NAME among those defined in /etc/flatpak/installations.d/. Using <b>--installation=default</b> is equivalent to using <b>--system</b>.</p>
<p><b>--app</b></p>
<p>Assume that all REFs are apps if not explicitly specified.</p>
<p><b>--runtime</b></p>
<p>Assume that all REFs are runtimes if not explicitly specified.</p>
<p><b>--destination-repo</b>=DEST</p>
<p>Create the repository in DEST under MOUNT-PATH, rather than the default location.</p>
<p><b>--allow-partial</b></p>
<p>Don't print a warning when exporting partially installed commits, for example locale extensions without all languages. These can cause problems when installing them, for example if the language config is different on the installing side.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p> <h2>EXAMPLES</h2>
<p><b>$ flatpak create-usb /run/media/mwleeds/1a9b4cb2-a7ef-4d9b-91a5-6eaf8fdd2bf6/ com.endlessm.wiki_art.en</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b>flatpak remote-modify</b>(1), <b><a href="/docs/linux/man/1-flatpak-install/">flatpak-install</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-list/">flatpak-list</a></b>(1), <b>ostree-create-usb</b>(1)</p>
