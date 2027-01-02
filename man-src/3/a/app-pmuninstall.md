---
title: "App::pmuninstall(3)"
name: "app-pmuninstall"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-pmuninstall/"
description: "App::pmuninstall – Uninstall modules"
---

<p>App::pmuninstall – Uninstall modules</p> <h2>DESCRIPTION</h2>
<p>App::pmuninstall is a fast module uninstaller. delete files from <b>.packlist</b>.</p>
<p>App::cpanminus and, App::cpanoutdated with a high affinity.</p> <h2>SYNOPSIS</h2>
<p>uninstall MODULE</p><pre><code>  $ pm-uninstall App::pmuninstall</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>-f, --force</dt> 
<dd>Uninstalls without prompts  <pre>  $ pm-uninstall -f App::pmuninstall
    </pre> </dd> 
<dt>-v, --verbose</dt> 
<dd>Turns on chatty output  <pre>  $ pm-uninstall -v App::cpnaminus
    </pre> </dd> 
<dt>-c, --checkdeps</dt> 
<dd>Check dependencies ( default on )  <pre>  $ pm-uninstall -c Plack
    </pre> </dd> 
<dt>-n, --no-checkdeps</dt> 
<dd>Don't check dependencies  <pre>  $ pm-uninstall -n LWP
    </pre> </dd> 
<dt>-q, --quiet</dt> 
<dd>Suppress some messages  <pre>  $ pm-uninstall -q Furl
    </pre> </dd> 
<dt>-h, --help</dt> 
<dd>Show help message  <pre>  $ pm-uninstall -h
    </pre> </dd> 
<dt>-V, --version</dt> 
<dd>Show version  <pre>  $ pm-uninstall -V
    </pre> </dd> 
<dt>-l, --local-lib</dt> 
<dd>Additional module path  <pre>  $ pm-uninstall -l extlib App::pmuninstall
    </pre> </dd> 
<dt>-L, --local-lib-contained</dt> 
<dd>Additional module path (don't include non-core modules)  <pre>  $ pm-uninstall -L extlib App::pmuninstall
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Yuji Shimada</p>
<p>Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>pm-uninstall</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
