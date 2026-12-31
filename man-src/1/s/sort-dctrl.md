---

title: "sort-dctrl(1)"
name: "sort-dctrl"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sort-dctrl/"
description: "sort-dctrl – sort Debian control files"
---

<p>sort-dctrl – sort Debian control files</p> <h2>SYNOPSIS</h2>
<p>sort-dctrl [options] [ file ... ]</p><p>sort-dctrl --copying | --help | --version | -ChV</p><h2>DESCRIPTION</h2>
<p>The <b>sort-dctrl</b> program sorts Debian control files according to specified criteria.</p>
<p>A Debian control (dctrl) file is a semistructured single-table database stored in a machine-parseable text file. Such a database consists of a set of records; each record is a mapping from field names to field content. Textually, records are separated by empty lines, while each field is encoded as one or more nonempty lines inside a record. A field starts with its name, followed by a colon, followed by the field content. The colon must reside on the first line of the field, and the first line must start with no whitespace. Subsequent lines, in contrast, always start with linear whitespace (one or more space or tab characters).</p>
<p>The <b>sort-dctrl</b> program recognizes two field types: string fields and version fields. Version fields act also as numeric fields. String fields are compared according to strict lexicographical octet-by-octet comparison, after ignoring any initial whitespace after the colon. Version fields are parsed and compared as Debian version numbers. When comparing version numbers, if a field content does not in fact conform to the version number syntax, it compares less than any field content that does conform, and equal to any other nonconforming field content. The <b>sort-dctrl</b> program assumes all fields are string fields unless told otherwise.</p>
<p>You can specify arbitrary number of keys for sorting, using the <b>-k</b> option. The keys are interpreted in a descending order of priority: the first key specified is primary, the second key specified is secondary, and so on. If two records compare equal under the primary key, then they are compared under the secondary key, and so on. If no keys are specified, a default key is assumed (the &quot;Package&quot; field with no modifiers).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-k </b><i>keyspec</i>, <b>--key-spec=</b><i>keyspec</i></dt> 
<dd>Specify one or more keys for sorting. You may specify this option any number of times. The <i>keyspec</i> argument consists of a comma-separated list of key specifications. Each key specification consists of the name of the field that serves as the key, optionally followed by a colon and key modifiers. The following key modifiers are supported:</dd>
</dl> <dl> 
<dt><b>r</b></dt> 
<dd>Invert the comparison for this key, reversing the sorting order.</dd> 
<dt><b>v</b></dt> 
<dd>Treat this field as a version number field.</dd> 
<dt><b>n</b></dt> 
<dd>Treat this field as numeric, which currently is synonymous with <b>v</b>.</dd>
</dl> <dl> 
<dt><b>-q</b>, <b>--quiet</b>, <b>--silent</b></dt> 
<dd>Output nothing to the standard output stream. Instead, exit immediately after finding the first match.</dd> 
<dt><b>-l </b><i>level</i>, <b>--errorlevel=</b><i>level</i></dt> 
<dd>Set log level to <i>level</i>. <i>level</i> is one of <b>fatal</b>, <b>important</b>, <b>informational</b> and <b>debug</b>, but the last may not be available, depending on the compile-time options. These categories are given here in order; every message that is emitted when <b>fatal</b> is in effect, will be emitted in the <b>important</b> error level, and so on. The default is <b>important</b>.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print out version information.</dd> 
<dt><b>-C</b>, <b>--copying</b></dt> 
<dd>Print out the copyright license. This produces much output; be sure to redirect or pipe it somewhere (such as your favourite pager).</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print out a help summary.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Here are some sample invocations of the program:</p>
<dl> 
<dt>sort-dctrl /var/lib/dpkg/available</dt> 
<dd>Output the <b>dpkg</b> <i>available</i> file sorted by the package name.</dd> 
<dt>sort-dctrl -k Version:v /var/lib/dpkg/available</dt> 
<dd>Output the <b>dpkg</b> <i>available</i> file sorted in ascending order of version numbers.</dd> 
<dt>sort-dctrl -k Version:vr /var/lib/dpkg/available</dt> 
<dd>Output the <b>dpkg</b> <i>available</i> file sorted in descending order of version numbers.</dd> 
<dt>sort-dctrl -k Package,Version:v /var/lib/dpkg/available</dt> 
<dd>Output the <b>dpkg</b> <i>available</i> file sorted primarily in ascending order of package names and secondarily in descending order of version numbers.</dd> 
<dt>sort-dctrl -k Installed-Size:n,Size:nr /var/lib/dpkg/available</dt> 
<dd>Output the <b>dpkg</b> <i>available</i> file sorted primarily in ascending order of installation sizes and secondarily in descending order of package sizes.</dd>
</dl> <h2>AUTHOR</h2>
<p>The program and this manual page were written by Antti-Juhani Kaijanaho &lt;ajk@debian.org&gt;.</p> <h2>SEE ALSO</h2>
<p>Debian Policy Manual. Published as the Debian package <b>debian-policy</b>. Also available in the Debian website.</p>
<p><b><a href="/docs/linux/man/1-grep-dctrl/">grep-dctrl</a></b>(1)</p>
