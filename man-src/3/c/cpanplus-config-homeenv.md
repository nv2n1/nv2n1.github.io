---
title: "CPANPLUS::Config::HomeEnv(3)"
name: "cpanplus-config-homeenv"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanplus-config-homeenv/"
description: "CPANPLUS::Config::HomeEnv – Set the environment for the CPANPLUS base dir"
---

<p>CPANPLUS::Config::HomeEnv – Set the environment for the CPANPLUS base dir</p> <h2>SYNOPSIS</h2>
<pre><code>  export PERL5_CPANPLUS_HOME=/home/moo/perls/conf/perl-5.8.9/</code></pre><h2>DESCRIPTION</h2>
<p>CPANPLUS::Config::HomeEnv is a CPANPLUS::Config file that allows the CPANPLUS user to specify where CPANPLUS gets its configuration from.</p>
<p>Setting the environment variable &quot;PERL5_CPANPLUS_HOME&quot; to a path location, determines where the &quot;.cpanplus&quot; directory will be located.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;setup&quot;</dt> 
<dd>Called by CPANPLUS::Configure.</dd>
</dl> <h2>AUTHOR</h2>
<p>Chris &quot;BinGOs&quot; Williams &lt;chris@bingosnet.co.uk&gt;</p>
<p>Contributions and patience from Jos Boumans the CPANPLUS guy!</p> <h2>LICENSE</h2>
<p>Copyright © Chris Williams and Jos Boumans.</p>
<p>This module may be used, modified, and distributed under the same terms as Perl itself. Please see the license that came with your Perl distribution for details.</p> <h2>SEE ALSO</h2>
<p>CPANPLUS</p>
