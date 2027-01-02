---
title: "App::perlimports::Sandbox(3)"
name: "app-perlimports-sandbox"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-perlimports-sandbox/"
description: "App::perlimports::Sandbox – Internal Tools for perlimports"
---

<p>App::perlimports::Sandbox – Internal Tools for perlimports</p> <h2>VERSION</h2>
<p>version 0.000060</p> <h3>pkg_for( $string )</h3>
<p>Returns a random module/package name, which can be used to eval arbitrary code. Requires the name of the module which will be imported into the package to be created.</p> <h3>eval_pkg( $module_name, $pkg_content )</h3>
<p>Takes a module name and content to eval. Returns the contents of $@. So, if it returns true, the &quot;eval&quot; failed.</p>
<p>Returns a random module/package name, which can be used to eval arbitrary code. Requires the name of the module which will be imported into the package to be created.</p> <h2>AUTHOR</h2>
<p>Olaf Alders &lt;olaf@wundercounter.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Olaf Alders.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
