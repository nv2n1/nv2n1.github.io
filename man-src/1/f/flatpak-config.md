---

title: "flatpak-config(1)"
name: "flatpak-config"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-config/"
description: "flatpak-config – Manage configuration"
---

<p>flatpak-config – Manage configuration</p> <h2>SYNOPSIS</h2>
<p>flatpak config [OPTION...]</p><p>flatpak config [OPTION...] --set KEY VALUE</p><p>flatpak config [OPTION...] --unset|--get KEY</p><h2>DESCRIPTION</h2>
<p>The flatpak config command shows or modifies the configuration of a flatpak installation. The following keys are supported:</p>
<p><i>languages</i></p>
<p>The languages that are included when installing Locale extensions. The value is a semicolon-separated list of two-letter language codes, or one of the special values * or *all*. If this key is unset, flatpak defaults to including the <i>extra-languages</i> key and the current locale.</p>
<p><i>extra-languages</i></p>
<p>This key is used when languages is not set, and it defines extra locale extensions on top of the system configured languages. The value is a semicolon-separated list of locale identifiers (language, optional locale, optional codeset, optional modifier) as documented by <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3) (for example, en;en_DK;zh_HK.big5hkscs;uz_UZ.utf8@cyrillic).</p>
<p><i>report-os-info</i></p>
<p>If this key is set to false or the no-report-os-info file exists at <b>FLATPAK_CONFIG_DIR</b> Flatpak will not report the OS name, version, and architecture from /etc/os-release to the Flatpak remote via the Flatpak-Os-Info HTTP header when pulling objects. The default value of the key if unset is true.</p>
<p>For configuration of individual remotes, see <b><a href="/docs/linux/man/1-flatpak-remote-modify/">flatpak-remote-modify</a></b>(1). For configuration of individual applications, see <b><a href="/docs/linux/man/1-flatpak-override/">flatpak-override</a></b>(1).</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>--list</b></p>
<p>Print all keys and their values.</p>
<p><b>--set</b></p>
<p>Set key KEY to VALUE.</p>
<p><b>--unset</b></p>
<p>Unset key KEY.</p>
<p><b>--get</b></p>
<p>Print value of KEY.</p>
<p><b>-u</b>, <b>--user</b></p>
<p>Configure per-user installation.</p>
<p><b>--system</b></p>
<p>Configure system-wide installation.</p>
<p><b>--installation=NAME</b></p>
<p>Configure the system-wide installation specified by NAME among those defined in /etc/flatpak/installations.d/. Using <b>--installation=default</b> is equivalent to using <b>--system</b>.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p> <h2>EXAMPLES</h2>
<p><b>$ flatpak config --set languages &quot;sv;en;fi&quot;</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-remote-modify/">flatpak-remote-modify</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-override/">flatpak-override</a></b>(1)</p>
