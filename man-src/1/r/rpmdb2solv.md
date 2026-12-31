---

title: "rpmdb2solv(1)"
name: "rpmdb2solv"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rpmdb2solv/"
description: "rpmdb2solv – convert the rpm database into a solv file"
---

<p>rpmdb2solv – convert the rpm database into a solv file</p> <h2>SYNOPSIS</h2>
<pre><code>rpmdb2solv [OPTIONS] [REFFILE.solv]</code></pre><h2>DESCRIPTION</h2>
<p>The rpmdb2solv tool reads rpm’s installed packages database and writes it in solv file format to standard output. You can make use of an old version of the database by specifying a <i>REFFILE.solv</i> file.</p>
<p><b>-o</b> <i>OUTFILE</i></p>
<p>Write the generated solv to <i>OUTFILE</i> instead of standard output.</p>
<p><b>-P</b></p>
<p>Print percentages as packages are being read in. The output format is like rpm’s --percent option.</p>
<p><b>-r</b> <i>ROOTDIR</i></p>
<p>Use <i>ROOTDIR</i> as root directory.</p>
<p><b>-D</b> <i>DBPATH</i></p>
<p>Use the database in the <i>DBPATH</i> directory.</p>
<p><b>-k</b></p>
<p>Read pubkeys from the rpm database instead of installed packages. Note that many distributions stopped storing pubkeys in the database but use a directory like <b>/var/lib/rpm/pubkeys</b> instead.</p>
<p><b>-A</b></p>
<p>Also scan the <b>/usr/share/appdata</b> for installed appdata files and create pseudo packages for each file.</p>
<p><b>-p</b> <i>PRODDIR</i></p>
<p>Also read SUSE product files from directory <i>PRODDIR</i>. The standard directory is <b>/etc/products.d</b>.</p>
<p><b>-n</b></p>
<p>Do not read any packages from the rpm database. This is useful together with <b>-p</b> to only convert SUSE products.</p>
<p><b>-C</b></p>
<p>Include the package changelog in the generated solv file.</p>
<p><b>-X</b></p>
<p>Autoexpand SUSE pattern and product provides into packages.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-rpms2solv/">rpms2solv</a>(1)</p> <h2>AUTHOR</h2>
<p>Michael Schroeder &lt;mls@suse.de&gt;</p>
