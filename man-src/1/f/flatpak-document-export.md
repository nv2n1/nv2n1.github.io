---

title: "flatpak-document-export(1)"
name: "flatpak-document-export"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-document-export/"
description: "flatpak-document-export – Export a file to a sandboxed application"
---

<p> flatpak-document-export &#8211; Export a file to a sandboxed application </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>flatpak document-export</code> [OPTION&#8230;] FILE</dt></dl>
<h2>DESCRIPTION</h2>
<dd>Creates a document id for a local file that can be exposed to sandboxed applications, allowing them access to files that they would not otherwise see. The exported files are exposed in a fuse filesystem at /run/user/$UID/doc/. </dd>
<p> This command also lets you modify the per-application permissions of the documents, granting or revoking access to the file on a per-application basis.</p>
<h2>OPTIONS</h2>
<p> The following options are understood: </p>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Show help options and exit.</dd></dl>
<p> <code>-u</code>, <code>--unique</code></p>
<dl>
<dd> Don&#8217;t reuse an existing document id for the file. This makes it safe to later remove the document when you&#8217;re finished with it.</dd></dl>
<p> <code>-t</code>, <code>--transient</code></p>
<dl>
<dd> The document will only exist for the length of the session. This is useful for temporary grants.</dd></dl>
<p> <code>-n</code>, <code>--noexist</code></p>
<dl>
<dd> Don&#8217;t require the file to exist already.</dd></dl>
<p> <code>-a</code>, <code>--app=APPID</code></p>
<dl>
<dd> Grant read access to the specified application. The <code>--allow</code> and <code>--forbid</code> options can be used to grant or remove additional privileges. This option can be used multiple times.</dd></dl>
<p> <code>-r</code>, <code>--allow-read</code></p>
<dl>
<dd> Grant read access to the applications specified with <code>--app</code>. This defaults to TRUE.</dd></dl>
<p> <code>--forbid-read</code></p>
<dl>
<dd> Revoke read access for the applications specified with <code>--app</code>.</dd></dl>
<p> <code>-w</code>, <code>--allow-write</code></p>
<dl>
<dd> Grant write access to the applications specified with <code>--app</code>.</dd></dl>
<p> <code>--forbid-write</code></p>
<dl>
<dd> Revoke write access for the applications specified with <code>--app</code>.</dd></dl>
<p> <code>-d</code>, <code>--allow-delete</code></p>
<dl>
<dd> Grant the ability to remove the document from the document portal to the applications specified with <code>--app</code>.</dd></dl>
<p> <code>--forbid-delete</code></p>
<dl>
<dd> Revoke the ability to remove the document from the document portal from the applications specified with <code>--app</code>.</dd></dl>
<p> <code>-g</code>, <code>--allow-grant-permission</code></p>
<dl>
<dd> Grant the ability to grant further permissions to the applications specified with <code>--app</code>.</dd></dl>
<p> <code>--forbid-grant-permission</code></p>
<dl>
<dd> Revoke the ability to grant further permissions for the applications specified with <code>--app</code>.</dd></dl>
<p> <code>-v</code>, <code>--verbose</code></p>
<dl>
<dd> Print debug information during command processing.</dd></dl>
<p> <code>--ostree-verbose</code></p>
<dl>
<dd> Print OSTree debug information during command processing.</dd></dl>
<h2>EXAMPLES</h2>
<p> <code>$ flatpak document-export --app=org.gnome.gedit ~/test.txt</code> </p>
<dl>
<dd>
<pre>
/run/user/1000/doc/e52f9c6a/test.txt
</pre>
</dd></dl>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-flatpak/">flatpak</a></code>(1), <code><a href="/docs/linux/man/1-flatpak-document-unexport/">flatpak-document-unexport</a></code>(1), <code><a href="/docs/linux/man/1-flatpak-document-info/">flatpak-document-info</a></code>(1), <code><a href="/docs/linux/man/1-flatpak-documents/">flatpak-documents</a></code>(1) </p>
