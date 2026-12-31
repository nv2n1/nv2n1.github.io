---

title: "xgfconfig(1)"
name: "xgfconfig"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xgfconfig/"
description: "xgfconfig – configuration program for Xgridfit"
---

<p><b>xgfconfig</b> - configuration program for Xgridfit</p> <h2>SYNOPSIS</h2>
<pre><code>xgfconfig options [list]</code></pre><h2>DESCRIPTION</h2>
<p><b>Xgfconfig</b> selects XSLT processors and RELAX NG validators for Xgridfit to use; it can also be used to specify a new Xgridfit base directory.</p>
<p>Xgridfit maintains lists of validators and processors; on starting, it consults these lists and runs the first validator and processor it can find. Xgfconfig reorders these lists so that your preferred programs are looked for first. Xgfconfig may be invoked in one of these forms:</p>
<p> <br/> $ xgfconfig --processors processor-list</p>
<p> <br/> $ xgfconfig --validators validator-list</p>
<p> <br/> $ xgfconfig --xgridfit-dir /xgridfit/directory</p>
<p> <br/> $ xgfconfig --show</p>
<p>The first of these selects processors (one or more of libxslt, lxml, xsltproc, saxon-6, saxon-9, xalan-j, xalan-c, 4xslt); the second selects validators (one or more of libxml2, lxml, jing, msv, rnv); the third specifies a complete path to the Xgridfit base directory (use it if you have installed Xgridfit in your own account rather than system wide); the fourth displays the current configuration.</p>
<p>Several of the processors and validators that Xgridfit knows about are Java programs; for these, Xgridfit needs the name and location of a .jar file (by default it assumes certain standard file names, found in /usr/share/java). Specify this with a hash-mark followed by a complete path-name for the file. Here are sample command lines:</p>
<p> <br/> $ xgfconfig -p saxon-9#/usr/local/share/java/saxon9he.jar lxml</p>
<p> <br/> $ xgfconfig --config=config.xml -V rnv msv#/home/me/java/msv.jar</p>
<p>The second of these commands stores the configuration in the file <i>config.xml</i> in the current directory. (When it starts, Xgridfit looks first for a file <i>config.xml</i> in the current directory; failing that, it looks for <i>~/.xgridfit/config.xml</i> (Linux/Mac) or <i>some-path</i> (Windows); finally it looks in the Xgridfit base directory before giving up and using the default configuration.)</p>
<p>An Xgridfit configuration file is a simple XML file, easily editable by users. The entries in it should be all but self-explanatory.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--config</dt> 
<dd>The configuration file to read or write. If this is not specified, Xgfconfig will search in the standard places (see above) for an existing configuration file for which the user has write privileges. Failing that, it will create a configuration file in the directory ~/.xgridfit (Linux/Mac) or some-dir (Windows). If the user is root or has administrative privileges, Xgfconfig will create the file in the Xgridfit base directory.</dd> 
<dt>-h, --help</dt> 
<dd>Display a help message and exit.</dd> 
<dt>-p, --processors</dt> 
<dd>The list following the options is a list of processors.</dd> 
<dt>-s, --show</dt> 
<dd>Display the current configuration and exit.</dd> 
<dt>-V, --validators</dt> 
<dd>The list following the options is a list of validators.</dd> 
<dt>-x, --xgridfit-dir</dt> 
<dd>Following the options is the full pathname of the Xgridfit base directory.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-fontforge/">fontforge</a></b>(1), <b><a href="/docs/linux/man/1-xgridfit/">xgridfit</a></b>(1), <b><a href="/docs/linux/man/1-ttx2xgf/">ttx2xgf</a></b>(1), <b><a href="/docs/linux/man/1-xgfupdate/">xgfupdate</a></b>(1).</p> <h2>AUTHOR</h2>
<p><b>Xgfconfig</b> was written by Peter Baker &lt;psb6m@virginia.edu&gt;.</p>
<p>This manual page was written by Peter Baker</p>
