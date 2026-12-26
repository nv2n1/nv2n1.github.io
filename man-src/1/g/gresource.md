---

title: "gresource(1)"
name: "gresource"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gresource/"
description: "gresource – GResource tool"
---

<p>gresource - GResource tool</p> <h2>SYNOPSIS</h2>
<pre><code>gresource [--section SECTION] list FILE [PATH]
gresource [--section SECTION] details FILE [PATH]
gresource [--section SECTION] extract FILE PATH
gresource sections FILE
gresource help [COMMAND]</code></pre><h2>DESCRIPTION</h2>
<p><b>gresource</b> offers a simple commandline interface to <b>GResource</b>. It lets you list and extract resources that have been compiled into a resource file or included in an ELF file (a binary or a shared library).</p>
<p>The file to operate on is specified by the <b>FILE</b> argument.</p>
<p>If an ELF file includes multiple sections with resources, it is possible to select which one to operate on with the <b>--section</b> option. Use the <b>sections</b> command to find available sections.</p> <h2>COMMANDS</h2>
<p><b>list</b></p> <p>Lists resources. If <b>SECTION</b> is given, only list resources in this section. If <b>PATH</b> is given, only list matching resources.</p><p><b>details</b></p> <p>Lists resources with details. If <b>SECTION</b> is given, only list resources in this section. If <b>PATH</b> is given, only list matching resources. Details include the section, size and compression of each resource.</p><p><b>extract</b></p> <p>Extracts the resource named by <b>PATH</b> to stdout. Note that resources may contain binary data.</p><p><b>sections</b></p> <p>Lists sections containing resources. This is only interesting if <b>FILE</b> is an ELF file.</p><p><b>help</b></p> <p>Prints help and exits.</p>
