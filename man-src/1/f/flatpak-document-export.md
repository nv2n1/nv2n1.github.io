---

title: "flatpak-document-export(1)"
name: "flatpak-document-export"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-document-export/"
description: "flatpak-document-export – Export a file to a sandboxed application"
---

<p>flatpak-document-export – Export a file to a sandboxed application</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak document-export [OPTION...] FILE</code></pre><h2>DESCRIPTION</h2>
<p>Creates a document id for a local file that can be exposed to sandboxed applications, allowing them access to files that they would not otherwise see. The exported files are exposed in a fuse filesystem at /run/user/$UID/doc/.</p>
<p>This command also lets you modify the per-application permissions of the documents, granting or revoking access to the file on a per-application basis.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>-u</b>, <b>--unique</b></p>
<p>Don't reuse an existing document id for the file. This makes it safe to later remove the document when you're finished with it.</p>
<p><b>-t</b>, <b>--transient</b></p>
<p>The document will only exist for the length of the session. This is useful for temporary grants.</p>
<p><b>-n</b>, <b>--noexist</b></p>
<p>Don't require the file to exist already.</p>
<p><b>-a</b>, <b>--app=APPID</b></p>
<p>Grant read access to the specified application. The <b>--allow</b> and <b>--forbid</b> options can be used to grant or remove additional privileges. This option can be used multiple times.</p>
<p><b>-r</b>, <b>--allow-read</b></p>
<p>Grant read access to the applications specified with <b>--app</b>. This defaults to TRUE.</p>
<p><b>--forbid-read</b></p>
<p>Revoke read access for the applications specified with <b>--app</b>.</p>
<p><b>-w</b>, <b>--allow-write</b></p>
<p>Grant write access to the applications specified with <b>--app</b>.</p>
<p><b>--forbid-write</b></p>
<p>Revoke write access for the applications specified with <b>--app</b>.</p>
<p><b>-d</b>, <b>--allow-delete</b></p>
<p>Grant the ability to remove the document from the document portal to the applications specified with <b>--app</b>.</p>
<p><b>--forbid-delete</b></p>
<p>Revoke the ability to remove the document from the document portal from the applications specified with <b>--app</b>.</p>
<p><b>-g</b>, <b>--allow-grant-permission</b></p>
<p>Grant the ability to grant further permissions to the applications specified with <b>--app</b>.</p>
<p><b>--forbid-grant-permission</b></p>
<p>Revoke the ability to grant further permissions for the applications specified with <b>--app</b>.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p> <h2>EXAMPLES</h2>
<p><b>$ flatpak document-export --app=org.gnome.gedit ~/test.txt</b></p>
 <pre>/run/user/1000/doc/e52f9c6a/test.txt</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-document-unexport/">flatpak-document-unexport</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-document-info/">flatpak-document-info</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-documents/">flatpak-documents</a></b>(1)</p>
