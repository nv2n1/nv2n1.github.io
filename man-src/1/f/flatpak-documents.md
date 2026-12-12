---

title: "flatpak-documents(1)"
name: "flatpak-documents"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-documents/"
description: "flatpak-documents – List exported files"
---

<p> flatpak-documents &#8211; List exported files </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>flatpak documents</code> [OPTION&#8230;] [APPID]</dt></dl>
<h2>DESCRIPTION</h2>
<dd>Lists exported files, with their document id and the full path to their origin. If an APPID is specified, only the files exported to this app are listed.</dd>
<h2>OPTIONS</h2>
<p> The following options are understood: </p>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Show help options and exit.</dd></dl>
<p> <code>-v</code>, <code>--verbose</code></p>
<dl>
<dd> Print debug information during command processing.</dd></dl>
<p> <code>--ostree-verbose</code></p>
<dl>
<dd> Print OSTree debug information during command processing.</dd></dl>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-flatpak/">flatpak</a></code>(1), <code><a href="/docs/linux/man/1-flatpak-document-export/">flatpak-document-export</a></code>(1), <code><a href="/docs/linux/man/1-flatpak-document-unexport/">flatpak-document-unexport</a></code>(1), <code><a href="/docs/linux/man/1-flatpak-document-info/">flatpak-document-info</a></code>(1) </p>
