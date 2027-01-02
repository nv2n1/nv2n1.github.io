---
title: "nix(1)"
name: "nix"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nix/"
description: "nix – a tool for reproducible and declarative configuration management"
---

<p><b>Warning</b> <br/> This program is <b></b><b>experimental</b> and its interface is subject to change.</p> <h2>Name</h2>
<p>nix - a tool for reproducible and declarative configuration management</p> <h2>Synopsis</h2>
<p>nix [option…] subcommand</p><p>where subcommand is one of the following:</p><p>Help commands:</p><ul> <li><b></b>nix help - show help about nix or a particular subcommand  </li> <li><b></b>nix help-stores - show help about store types and their settings</li>
</ul><p>Main commands:</p><ul> <li><b></b>nix build - build a derivation or fetch a store path  </li> <li><b></b>nix develop - run a bash shell that provides the build environment of a derivation  </li> <li><b></b>nix flake - manage Nix flakes  </li> <li><b></b>nix profile - manage Nix profiles  </li> <li><b></b>nix run - run a Nix application  </li> <li><b></b>nix search - search for packages</li>
</ul><p>Main commands:</p><dl> 
<dt>•</dt> 
<dd><b></b>nix repl - start an interactive environment for evaluating Nix expressions</dd>
</dl><p>Infrequently used commands:</p><ul> <li><b></b>nix bundle - bundle an application so that it works outside of the Nix store  </li> <li><b></b>nix copy - copy paths between Nix stores  </li> <li><b></b>nix edit - open the Nix expression of a Nix package in $EDITOR  </li> <li><b></b>nix eval - evaluate a Nix expression  </li> <li><b></b>nix fmt - reformat your code in the standard style  </li> <li><b></b>nix formatter - build or run the formatter  </li> <li><b></b>nix log - show the build log of the specified packages or paths, if available  </li> <li><b></b>nix path-info - query information about store paths  </li> <li><b></b>nix registry - manage the flake registry  </li> <li><b></b>nix why-depends - show why a package has another package in its closure</li>
</ul><p>Utility/scripting commands:</p><ul> <li><b></b>nix config - manipulate the Nix configuration  </li> <li><b></b>nix daemon - daemon to perform store operations on behalf of non-root clients  </li> <li><b></b>nix derivation - Work with derivations, Nix’s notion of a build plan.  </li> <li><b></b>nix env - manipulate the process environment  </li> <li><b></b>nix hash - compute and convert cryptographic hashes  </li> <li><b></b>nix key - generate and convert Nix signing keys  </li> <li><b></b>nix nar - create or inspect NAR files  </li> <li><b></b>nix print-dev-env - print shell code that can be sourced by bash to reproduce the build environment of a derivation  </li> <li><b></b>nix realisation - manipulate a Nix realisation  </li> <li><b></b>nix store - manipulate a Nix store</li>
</ul><p>Commands for upgrading or troubleshooting your Nix installation:</p><dl> 
<dt>•</dt> 
<dd><b></b>nix upgrade-nix - upgrade Nix to the latest stable version</dd>
</dl><h2>Examples</h2>
<dl> 
<dt>•</dt> 
<dd>Create a new flake:</dd>
</dl>

<pre># nix flake new hello
# cd hello
</pre>
<dl> 
<dt>•</dt> 
<dd>Build the flake in the current directory:</dd>
</dl>

<pre># nix build
# ./result/bin/hello
Hello, world!
</pre>
<dl> 
<dt>•</dt> 
<dd>Run the flake in the current directory:</dd>
</dl>

<pre># nix run
Hello, world!
</pre>
<dl> 
<dt>•</dt> 
<dd>Start a development shell for hacking on this flake:</dd>
</dl>

<pre># nix develop
# unpackPhase
# cd hello-*
# configurePhase
# buildPhase
# ./hello
Hello, world!
# installPhase
# ../outputs/out/bin/hello
Hello, world!
</pre> <h2>Description</h2>
<p>Nix is a tool for building software, configurations and other artifacts in a reproducible and declarative way. For more information, see the <b>Nix homepage</b> or the <b>Nix</b> <b>manual</b>.</p> <h2>Installables</h2> <p><b>Warning</b> <br/> Installables are part of the unstable <b></b>nix-command experimental feature, and subject to change without notice.</p> <p>Many nix subcommands operate on one or more <i>installables</i>. These are command line arguments that represent something that can be realised in the Nix store.</p>
<p>The following types of installable are supported by most commands:</p>
<dl> 
<dt>•</dt> 
<dd><b>Flake output attribute</b> (experimental)  </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>This is the default</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd><b>Store path</b>  </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>This is assumed if the argument is a Nix store path or a symlink to a Nix store path</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd><b>Nix file</b>, optionally qualified by an attribute path  </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Specified with --file/-f</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd><b>Nix expression</b>, optionally qualified by an attribute path  </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Specified with --expr</dd>
</dl> <p>For most commands, if no installable is specified, . is assumed. That is, Nix will operate on the default flake output attribute of the flake in the current directory.</p> <h3>Flake output attribute</h3> <p><b>Warning</b> <br/> Flake output attribute installables depend on both the <b></b>flakes and <b></b>nix-command experimental features, and subject to change without notice.</p> <p>Example: nixpkgs#hello</p>
<p>These have the form <i>flakeref</i>[#<i>attrpath</i>], where <i>flakeref</i> is a <b>flake reference</b> and <i>attrpath</i> is an optional attribute path. For more information on flakes, see <b>the </b>nix flake manual page. Flake references are most commonly a flake identifier in the flake registry (e.g. nixpkgs), or a raw path (e.g. /path/to/my-flake or . or ../foo), or a full URL (e.g. github:nixos/nixpkgs or path:.)</p>
<p>When the flake reference is a raw path (a path without any URL scheme), it is interpreted as a path: or git+file: url in the following way:</p>
<dl> 
<dt>•</dt> 
<dd>If the path is within a Git repository, then the url will be of the form git+file://[GIT_REPO_ROOT]?dir=[RELATIVE_FLAKE_DIR_PATH] where GIT_REPO_ROOT is the path to the root of the git repository, and RELATIVE_FLAKE_DIR_PATH is the path (relative to the directory root) of the closest parent of the given path that contains a flake.nix within the git repository. If no such directory exists, then Nix will error-out.</dd>
<dd>Note that the search will only include files indexed by git. In particular, files which are matched by .gitignore or have never been git add-ed will not be available in the flake. If this is undesirable, specify path:&lt;directory&gt; explicitly;</dd> 
 
<dd>For example, if /foo/bar is a git repository with the following structure:</dd></dl>

<pre>.
└── baz
  ├── blah
  │   └── file.txt
  └── flake.nix
</pre>
<dl> 
 
<dd>Then /foo/bar/baz/blah will resolve to git+file:///foo/bar?dir=baz</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>If the supplied path is not a git repository, then the url will have the form path:FLAKE_DIR_PATH where FLAKE_DIR_PATH is the closest parent of the supplied path that contains a flake.nix file (within the same file-system). If no such directory exists, then Nix will error-out.</dd>
<dd>For example, if /foo/bar/flake.nix exists, then /foo/bar/baz/ will resolve to path:/foo/bar</dd></dl>
<p>If <i>attrpath</i> is omitted, Nix tries some default values; for most subcommands, the default is packages.<i>system</i>.default (e.g. packages.x86_64-linux.default), but some subcommands have other defaults. If <i>attrpath</i> <i>is</i> specified, <i>attrpath</i> is interpreted as relative to one or more prefixes; for most subcommands, these are packages.<i>system</i>, legacyPackages.*system* and the empty prefix. Thus, on x86_64-linux nix build nixpkgs#hello will try to build the attributes packages.x86_64-linux.hello, legacyPackages.x86_64-linux.hello and hello.</p>
<p>If <i>attrpath</i> begins with . then no prefixes or defaults are attempted. This allows the form <i>flakeref</i>[#.<i>attrpath</i>], such as github:NixOS/nixpkgs#.lib.fakeSha256 to avoid a search of packages.*system*.lib.fakeSha256</p> <h3>Store path</h3>
<p>Example: /nix/store/10l19qifk7hjjq47px8m2prqk1gv4isy-hello-2.10</p>
<p>These are paths inside the Nix store, or symlinks that resolve to a path in the Nix store.</p>
<p>A <b>store derivation</b> is also addressed by store path.</p>
<p>Example: /nix/store/p7gp6lxdg32h4ka1q398wd9r2zkbbz2v-hello-2.10.drv</p>
<p>If you want to refer to an output path of that store derivation, add the output name preceded by a caret (^).</p>
<p>Example: /nix/store/p7gp6lxdg32h4ka1q398wd9r2zkbbz2v-hello-2.10.drv^out</p>
<p>All outputs can be referred to at once with the special syntax ^*.</p>
<p>Example: /nix/store/p7gp6lxdg32h4ka1q398wd9r2zkbbz2v-hello-2.10.drv^*</p> <h3>Nix file</h3>
<p>Example: --file /path/to/nixpkgs hello</p>
<p>When the option -f / --file <i>path</i> [<i>attrpath</i>…] is given, installables are interpreted as the value of the expression in the Nix file at <i>path</i>. If attribute paths are provided, commands will operate on the corresponding values accessible at these paths. The Nix expression in that file, or any selected attribute, must evaluate to a derivation.</p> <h3>Nix expression</h3>
<p>Example: --expr 'import &lt;nixpkgs&gt; {}' hello</p>
<p>When the option --expr <i>expression</i> [<i>attrpath</i>…] is given, installables are interpreted as the value of the of the Nix expression. If attribute paths are provided, commands will operate on the corresponding values accessible at these paths. The Nix expression, or any selected attribute, must evaluate to a derivation.</p>
<p>You may need to specify --impure if the expression references impure inputs (such as &lt;nixpkgs&gt;).</p> <h3>Derivation output selection</h3>
<p>Derivations can have multiple outputs, each corresponding to a different store path. For instance, a package can have a bin output that contains programs, and a dev output that provides development artifacts like C/C++ header files. The outputs on which nix commands operate are determined as follows:</p>
<dl> 
<dt>•</dt> 
<dd>You can explicitly specify the desired outputs using the syntax <i>installable</i>^<i>output1</i>,<i>…</i>,<i>outputN</i> — that is, a caret followed immediately by a comma-separated list of derivation outputs to select. For installables specified as <b>Flake output attributes</b> or <b>Store paths</b>, the output is specified in the same argument:</dd>
<dd>For example, you can obtain the dev and static outputs of the glibc package:</dd></dl>

<pre># nix build 'nixpkgs#glibc^dev,static'
# ls ./result-dev/include/ ./result-static/lib/
…
</pre>
<dl> 
 
<dd>and likewise, using a store path to a “drv” file to specify the derivation:</dd>
</dl>

<pre># nix build '/nix/store/fpq78s2h8ffh66v2iy0q1838mhff06y8-glibc-2.33-78.drv^dev,static'
…
</pre>
<dl> 
 
<dd>For --expr and -f/--file, the derivation output is specified as part of the attribute path:</dd>
</dl>

<pre>$ nix build -f '&lt;nixpkgs&gt;' 'glibc^dev,static'
$ nix build --impure --expr 'import &lt;nixpkgs&gt; { }' 'glibc^dev,static'
</pre>
<dl> 
 
<dd>This syntax is the same even if the actual attribute path is empty:</dd>
</dl>

<pre>$ nix build --impure --expr 'let pkgs = import &lt;nixpkgs&gt; { }; in pkgs.glibc' '^dev,static'
</pre>
<dl> 
<dt>•</dt> 
<dd>You can also specify that <i>all</i> outputs should be used using the syntax <i>installable</i>^*. For example, the following shows the size of all outputs of the glibc package in the binary cache:</dd>
</dl>

<pre># nix path-info --closure-size --eval-store auto --store https://cache.nixos.org 'nixpkgs#glibc^*'
/nix/store/i2fn2mjgihz960bwa7ldab5ra5fhxznh-glibc-2.33-123                 33208200
/nix/store/n2wnn3i47w6dbylh64hdjzgd5rrprdn8-glibc-2.33-123-bin             36142896
/nix/store/v7dyz518sbkzl8x2a1sgk1lwsfd3d6gm-glibc-2.33-123-debug          155787312
/nix/store/z4hv6ybyinqw9a3dwyl5k66a91aggylj-glibc-2.33-123-static          42488328
/nix/store/lrjirf0j1rjnvif6amyp9pfcqr2km385-glibc-2.33-123-dev             44200560
</pre>
<dl> 
 
<dd>and likewise, using a store path to a “drv” file to specify the derivation:</dd>
</dl>

<pre># nix path-info --closure-size '/nix/store/fpq78s2h8ffh66v2iy0q1838mhff06y8-glibc-2.33-78.drv^*'
…
</pre>
<dl> 
<dt>•</dt> 
<dd>If you didn’t specify the desired outputs, but the derivation has an attribute meta.outputsToInstall, Nix will use those outputs. For example, since the package nixpkgs#libxml2 has this attribute:</dd>
</dl>

<pre># nix eval 'nixpkgs#libxml2.meta.outputsToInstall'
[ &quot;bin&quot; &quot;man&quot; ]
</pre>
<dl> 
 
<dd>a command like nix shell nixpkgs#libxml2 will provide only those two outputs by default.</dd> 
 
<dd>Note that a <b>store derivation</b> doesn’t have any attributes like meta, and thus this case doesn’t apply to it.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Otherwise, Nix will use all outputs of the derivation.</dd>
</dl> <h2>Nix stores</h2>
<p>Most nix subcommands operate on a <i>Nix store</i>. The various store types are documented in the <b>Store Types</b> section of the manual.</p>
<p>The same information is also available from the <b></b>nix help-stores command.</p> <h2>Shebang interpreter</h2>
<p>The nix command can be used as a #! interpreter. Arguments to Nix can be passed on subsequent lines in the script.</p>
<p>Verbatim strings may be passed in double backtick (``) quotes. Sequences of <i>n</i> backticks of 3 or longer are parsed as <i>n-1</i> literal backticks. A single space before the closing `` is ignored if present.</p>
<p>--file and --expr resolve relative paths based on the script location.</p>
<p>Examples:</p>

<pre>#!/usr/bin/env nix
#! nix shell --file ``&lt;nixpkgs&gt;`` hello cowsay --command bash
hello | cowsay
</pre>
<p>or with <b>flakes</b>:</p>

<pre>#!/usr/bin/env nix
#! nix shell nixpkgs#bash nixpkgs#hello nixpkgs#cowsay --command bash
hello | cowsay
</pre>
<p>or with an <b>expression</b>:</p>

<pre>#! /usr/bin/env nix
#! nix shell --impure --expr ``
#! nix with (import (builtins.getFlake &quot;nixpkgs&quot;) {});
#! nix terraform.withPlugins (plugins: [ plugins.openstack ])
#! nix ``
#! nix --command bash
terraform &quot;$@&quot;
</pre>
<p>or with cascading interpreters. Note that the #! nix lines don’t need to follow after the first line, to accommodate other interpreters.</p>

<pre>#!/usr/bin/env nix
//! ```cargo
//! [dependencies]
//! time = &quot;0.1.25&quot;
//! ```
/*
#!nix shell nixpkgs#rustc nixpkgs#rust-script nixpkgs#cargo --command rust-script
*/
fn main() {
    for argument in std::env::args().skip(1) {
        println!(&quot;{}&quot;, argument);
    };
    println!(&quot;{}&quot;, std::env::var(&quot;HOME&quot;).expect(&quot;&quot;));
    println!(&quot;{}&quot;, time::now().rfc822z());
}
// vim: ft=rust
</pre> <h2>Options</h2> <h3>Logging-related options</h3>
<dl> 
<dt>•</dt> 
<dd><b></b>--debug</dd>
<dd>Set the logging verbosity level to ‘debug’.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--log-format <i>format</i></dd>
<dd>Set the format of log output; one of raw, internal-json, bar or bar-with-logs.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--print-build-logs / -L</dd>
<dd>Print full build logs on standard error.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--quiet</dd>
<dd>Decrease the logging verbosity level.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--verbose / -v</dd>
<dd>Increase the logging verbosity level.</dd></dl> <h3>Miscellaneous global options</h3>
<dl> 
<dt>•</dt> 
<dd><b></b>--help</dd>
<dd>Show usage information.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--offline</dd>
<dd>Disable substituters and consider all previously downloaded files up-to-date.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--option <i>name</i> <i>value</i></dd>
<dd>Set the Nix configuration setting <i>name</i> to <i>value</i> (overriding nix.conf).</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--refresh</dd>
<dd>Consider all previously downloaded files out-of-date.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--version</dd>
<dd>Show version information.</dd></dl> <p><b>Note</b></p>
<p>See <b></b>man nix.conf for overriding configuration settings with command line flags.</p>
