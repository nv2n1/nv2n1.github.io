---
title: "fvwm2-config(1)"
name: "fvwm2-config"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fvwm2-config/"
description: "fvwm-config – query an existing fvwm installation"
---

<p>fvwm-config – query an existing fvwm installation</p> <h2>SYNOPSIS</h2>
<pre><code>fvwm-config [--help] [--version] [--info] [--prefix] [--exec-prefix] [--bindir] [--datadir] [--libexecdir] [--sysconfdir] [--mandir] [--localedir] [--fvwm-moduledir] [--fvwm-datadir] [--fvwm-perllibdir] [--default-imagepath] [--default-userdir] [--fvwm-exe] [--supports] [--supports-&lt;feature&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>fvwm-config</b> is a shell script that provides an information about the fvwm version, installation directories, built-in paths and supported features.</p> <h2>OPTIONS</h2>
<p><b>fvwm-config</b> prints to the standard output in all options. Both short and long GNU-like option names may be used.</p>
<dl> 
<dt><b>-h --help -?</b></dt> 
<dd>prints the short usage</dd> 
<dt><b>-v --version -V</b></dt> 
<dd>prints the version</dd> 
<dt><b>-i --info</b></dt> 
<dd>prints the full info page</dd> 
<dt><b>-P --prefix</b></dt> 
<dd>prints the installation prefix</dd> 
<dt><b>-E --exec-prefix</b></dt> 
<dd>prints the installation exec-prefix</dd> 
<dt><b>-B --bindir</b></dt> 
<dd>prints the installation bindir</dd> 
<dt><b>-D --datadir</b></dt> 
<dd>prints the installation datadir</dd> 
<dt><b>-L --libexecdir</b></dt> 
<dd>prints the installation libexecdir</dd> 
<dt><b>-S --sysconfdir</b></dt> 
<dd>prints the installation sysconfdir</dd> 
<dt><b>-M --mandir</b></dt> 
<dd>prints the installation mandir</dd> 
<dt><b>-O --localedir</b></dt> 
<dd>prints the installation localedir</dd> 
<dt><b>-m --fvwm-moduledir</b></dt> 
<dd>prints FVWM_MODULEDIR, where the modules are installed</dd> 
<dt><b>-d --fvwm-datadir</b></dt> 
<dd>prints FVWM_DATADIR, where the system wide configs are installed</dd> 
<dt><b>-p --fvwm-perllibdir</b></dt> 
<dd>prints FVWM_PERLLIBDIR, where the perl library is installed</dd> 
<dt><b>-I --default-imagepath</b></dt> 
<dd>prints the built-in ImagePath</dd> 
<dt><b>-U --default-userdir</b></dt> 
<dd>prints the default FVWM_USERDIR, note: $HOME is not expanded</dd> 
<dt><b>-e --fvwm-exe</b></dt> 
<dd>prints the fvwm executable name (in bindir)</dd> 
<dt><b>-s --supports</b></dt> 
<dd>lists all supported features, one per line</dd> 
<dt><b>--supports-</b><i>&lt;feature&gt;</i></dt> 
<dd>prints nothing, returns: 0 if the <i>&lt;feature&gt;</i> is supported, 100 if not, 200 if unknown. All or supported feature names may be found using <i>--info</i> or <i>--supports</i> respectively.</dd>
</dl> <h2>USAGE</h2>
<p>Here are some real life usages.</p>
<p>Checks for xft support:</p>
<pre>if fvwm-config --supports-xft;
  then echo 1; else echo 0; fi
</pre>
<p><i>fvwm-themes</i> package checks for the correct <i>fvwm</i> version installed using:</p>
<pre>fvwm-config --version
</pre><p>and tries to use the same installation directories:</p><pre>fvwm-config --bindir --mandir --fvwm-datadir
</pre>
<p>A way to find the full path to the fvwm executable:</p>
<pre>echo `fvwm-config --bindir`/`fvwm-config --fvwm-exe`
</pre>
<p>A way to start modules in perl:</p>
<pre>use lib `fvwm-config -p | tr -d '0`;
use FVWM::Module;
</pre>
<p>For a more human readable output, try:</p>
<pre>fvwm-config --info
</pre> <h2>COPYING</h2>
<p><b>fvwm-config</b> is a part of fvwm package and distributed by the same terms, see GNU GPL.</p> <h2>AUTHOR</h2>
<p>Mikhael Goikhman &lt;migo@homemail.com&gt;</p>
