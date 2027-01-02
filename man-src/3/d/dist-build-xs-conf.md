---
title: "Dist::Build::XS::Conf(3)"
name: "dist-build-xs-conf"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-build-xs-conf/"
description: "Dist::Build::XS::Conf – Configure-time utilities for Dist::Build for using C headers, libraries, or OS features"
---

<p>Dist::Build::XS::Conf – Configure-time utilities for Dist::Build for using C headers, libraries, or OS features</p> <h2>VERSION</h2>
<p>version 0.028</p> <h2>SYNOPSIS</h2>
<pre><code> load_extension("Dist::Build::XS");
 load_extension("Dist::Build::XS::Conf");
 
 find_libraries_for(source =&gt; &lt;&lt;'EOF', libs =&gt; [ ['socket'], ['moonlaser'] ]);
 #include &lt;stdio.h&gt;
 #include &lt;sys/socket.h&gt;
 int main(int argc, char *argv[]) {
   printf("PF_MOONLASER is %d\n", PF_MOONLASER);
   return 0;
 }
 EOF
 add_xs(module_name =&gt; 'Socket::MoonLaser');</code></pre><h3>DESCRIPTION</h3><p>This module integrates ExtUtils::Builder::Conf into Dist::Build::XS. Any arguments found with any of the "find_*" or "try_find_*" functions will be automatically added to the build when calling "add_xs".</p><h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
