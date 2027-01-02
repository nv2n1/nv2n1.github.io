---
title: "App::DocKnot::Config(3)"
name: "app-docknot-config"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-docknot-config/"
description: "App::DocKnot::Config – Read and return DocKnot package configuration"
---

<p>App::DocKnot::Config – Read and return DocKnot package configuration</p> <h2>SYNOPSIS</h2>
<pre><code>    use App::DocKnot::Config;
    my $reader = App::DocKnot::Config-&gt;new({ metadata =&gt; 'docs/docknot.yaml' });
    my $config = $reader-&gt;config();
    my $global_config = $reader-&gt;global_config();</code></pre><h2>REQUIREMENTS</h2>
<p>Perl 5.24 or later and the modules File::BaseDir, File::ShareDir, Kwalify, and YAML::XS, all of which are available from CPAN.</p> <h2>DESCRIPTION</h2>
<p>This component of DocKnot reads and returns the DocKnot global configuration and the configuration for a package. It takes as input a directory of metadata and returns either the global configuration or the package configuration as a hash.</p>
<p>The global configuration and additional metadata about specific licenses is loaded via File::BaseDir and therefore uses XDG paths by default. This means that the configuration and supplemental license metadata is found by searching the following paths in order:</p>
<dl> 
<dt>1.</dt> 
<dd><i>$XDG_CONFIG_HOME</i><i>/docknot</i> (<i></i><i>$HOME</i><i>/.config/docknot</i> by default)</dd> 
<dt>2.</dt> 
<dd><i>$XDG_CONFIG_DIRS</i><i>/docknot</i> (<i>/etc/xdg/docknot</i> by default)</dd> 
<dt>3.</dt> 
<dd>Files included in the package.</dd>
</dl>
<p>The global configuration file should be named <i>config.yaml</i> in that directory. The license metadata should be named <i>licenses.yaml</i>.</p>
<p>Default license metadata is included with the App::DocKnot module and is used unless more specific configuration files exist. Be aware that, if such a configuration file exists, the data is not merged and only the configuration file is used.</p>  <h2>Global Configuration</h2>
<p>The global configuration file (<i>$HOME</i><i>/.config/docknot/config.yaml</i> by default) may contain the following keys:</p>
<dl> 
<dt>archivedir</dt> 
<dd>Specifies the directory into which distribution tarballs are placed by the &quot;docknot release&quot; command. The current distribution will be put in a subdirectory named after the &quot;distribution.section&quot; key in the package configuration. Older versions will be moved to the <i>ARCHIVE</i> subdirectory of <i>archivedir</i>. <p>If this is not specified, the <b>-a</b> option to &quot;docknot release&quot; is mandatory.</p> </dd> 
<dt>distdir</dt> 
<dd>Specifies the directory into which to build and store distribution tarballs (via the &quot;docknot dist&quot; command). Subdirectories of this directory are used as working directories while the distribution is being built, and the final tarballs are stored in this directory. <p>If this is not specified, the <b>-d</b> options to &quot;docknot dist&quot; and &quot;docknot release&quot; is mandatory.</p> </dd> 
<dt>pgp_key</dt> 
<dd>Sign distribution tarballs generated via &quot;docknot dist&quot; with this PGP key. Equivalent to the <b>-p</b> option to &quot;docknot dist&quot;.</dd> 
<dt>versions</dt> 
<dd>Path to the <i>.versions</i> file that should be updated by &quot;docknot release&quot;. A <i>.versions</i> file records the versions and release dates of software packages. See App::Docknot::Spin::Versions for more information.</dd>
</dl> <h2>CLASS METHODS</h2>
<dl> 
<dt>new(ARGS)</dt> 
<dd>Create a new App::DocKnot::Config object. This should be used for all subsequent actions. ARGS should be a hash reference with one or more of the following keys:</dd>
</dl> <dl> 
<dt>metadata</dt> 
<dd>The path to the metadata for a package. Default: <i>docs/docknot.yaml</i> relative to the current directory.</dd>
</dl>  <h2>INSTANCE METHODS</h2>
<dl> 
<dt><b>config()</b></dt> 
<dd>Load the metadata for the package and return it as a hash. The possible keys of this hash and the possible values are not yet documented.</dd> 
<dt><b>global_config()</b></dt> 
<dd>Load the global DocKnot configuration and return it as a hash.</dd>
</dl> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;rra@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2013-2022 Russ Allbery &lt;rra@cpan.org&gt;</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p><b>docknot</b>(1), App::DocKnot::Dist, App::DocKnot::Release, App::DocKnot::Spin::Versions</p>
<p>This module is part of the App-DocKnot distribution. The current version of DocKnot is available from CPAN, or directly from its web site at &lt;https://www.eyrie.org/~eagle/software/docknot/&gt;.</p>
