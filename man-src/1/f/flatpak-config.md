---

title: "flatpak-config(1)"
name: "flatpak-config"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-config/"
description: "flatpak-config – Manage configuration"
---

<p> flatpak-config &#8211; Manage configuration </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>flatpak config</code> [OPTION&#8230;]</dt>
<dt> <code>flatpak config</code> [OPTION&#8230;] &#8211;set KEY VALUE</dt>
<dt> <code>flatpak config</code> [OPTION&#8230;] &#8211;unset|&#8211;get KEY</dt></dl>
<h2>DESCRIPTION</h2>
<dd>The flatpak config command shows or modifies the configuration of a flatpak installation. The following keys are supported: </dd>
<p> <i>languages</i></p>
<dl>
<dd> The languages that are included when installing Locale extensions. The value is a semicolon-separated list of two-letter language codes, or one of the special values * or all. If this key is unset, flatpak defaults to including the <i>extra-languages</i> key and the current locale.</dd></dl>
<p> <i>extra-languages</i></p>
<dl>
<dd> This key is used when languages is not set, and it defines extra locale extensions on top of the system configured languages. The value is a semicolon-separated list of locale identifiers (language, optional locale, optional codeset, optional modifier) as documented by <code><a href="/docs/linux/man/3-setlocale/">setlocale</a></code>(3) (for example, en;en_DK;zh_HK.big5hkscs;uz_UZ.utf8 [at] cyrillic).</dd></dl>
<p> For configuration of individual remotes, see <code><a href="/docs/linux/man/1-flatpak-remote-modify/">flatpak-remote-modify</a></code>(1). For configuration of individual applications, see <code><a href="/docs/linux/man/1-flatpak-override/">flatpak-override</a></code>(1).</p>
<h2>OPTIONS</h2>
<p> The following options are understood: </p>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Show help options and exit.</dd></dl>
<p> <code>--list</code></p>
<dl>
<dd> Print all keys and their values.</dd></dl>
<p> <code>--set</code></p>
<dl>
<dd> Set key KEY to VALUE.</dd></dl>
<p> <code>--unset</code></p>
<dl>
<dd> Unset key KEY.</dd></dl>
<p> <code>--get</code></p>
<dl>
<dd> Print value of KEY.</dd></dl>
<p> <code>--user</code></p>
<dl>
<dd> Configure per-user installation.</dd></dl>
<p> <code>--system</code></p>
<dl>
<dd> Configure system-wide installation.</dd></dl>
<p> <code>--installation=NAME</code></p>
<dl>
<dd> Configure the system-wide installation specified by NAME among those defined in /etc/flatpak/installations.d/. Using <code>--installation=default</code> is equivalent to using <code>--system</code>.</dd></dl>
<p> <code>-v</code>, <code>--verbose</code></p>
<dl>
<dd> Print debug information during command processing.</dd></dl>
<p> <code>--ostree-verbose</code></p>
<dl>
<dd> Print OSTree debug information during command processing.</dd></dl>
<h2>EXAMPLES</h2>
<p> <code>$ flatpak config --set languages &quot;sv;en;fi&quot;</code></p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-flatpak/">flatpak</a></code>(1), <code><a href="/docs/linux/man/1-flatpak-remote-modify/">flatpak-remote-modify</a></code>(1), <code><a href="/docs/linux/man/1-flatpak-override/">flatpak-override</a></code>(1) </p>
