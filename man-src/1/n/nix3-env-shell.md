---
title: "nix3-env-shell(1)"
name: "nix3-env-shell"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nix3-env-shell/"
description: "nix env shell – run a shell in which the specified packages are available"
---

<p><b>Warning</b> <br/> This program is <b></b><b>experimental</b> and its interface is subject to change.</p> <h2>Name</h2>
<p>nix env shell - run a shell in which the specified packages are available</p> <h2>Synopsis</h2>
<pre><code>nix env shell [option…] installables…</code></pre><h2>Examples</h2>
<dl> 
<dt>•</dt> 
<dd>Start a shell providing youtube-dl from the nixpkgs flake:</dd>
</dl>

<pre># nix shell nixpkgs#youtube-dl
# youtube-dl --version
2020.11.01.1
</pre>
<dl> 
<dt>•</dt> 
<dd>Start a shell providing GNU Hello from NixOS 20.03:</dd>
</dl>

<pre># nix shell nixpkgs/nixos-20.03#hello
</pre>
<dl> 
<dt>•</dt> 
<dd>Run GNU Hello:</dd>
</dl>

<pre># nix shell nixpkgs#hello --command hello --greeting 'Hi everybody!'
Hi everybody!
</pre>
<dl> 
<dt>•</dt> 
<dd>Run multiple commands in a shell environment:</dd>
</dl>

<pre># nix shell nixpkgs#gnumake --command sh -c &quot;cd src &amp;&amp; make&quot;
</pre>
<dl> 
<dt>•</dt> 
<dd>Run GNU Hello in a chroot store:</dd>
</dl>

<pre># nix shell --store ~/my-nix nixpkgs#hello --command hello
</pre>
<dl> 
<dt>•</dt> 
<dd>Start a shell providing GNU Hello in a chroot store:</dd>
</dl>

<pre># nix shell --store ~/my-nix nixpkgs#hello nixpkgs#bashInteractive --command bash
</pre>
<dl> 
 
<dd>Note that it’s necessary to specify bash explicitly because your default shell (e.g. /bin/bash) generally will not exist in the chroot.</dd>
</dl> <h2>Description</h2>
<p>nix shell runs a command in an environment in which the $PATH variable provides the specified <b></b><i>installables</i>. If no command is specified, it starts the default shell of your user account specified by $SHELL.</p> <h2>Use as a #!-interpreter</h2>
<p>You can use nix as a script interpreter to allow scripts written in arbitrary languages to obtain their own dependencies via Nix. This is done by starting the script with the following lines:</p>

<pre>#! /usr/bin/env nix
#! nix shell installables --command real-interpreter
</pre>
<p>where <i>real-interpreter</i> is the “real” script interpreter that will be invoked by nix shell after it has obtained the dependencies and initialised the environment, and <i>installables</i> are the attribute names of the dependencies in Nixpkgs.</p>
<p>The lines starting with #! nix specify options (see above). Note that you cannot write #! /usr/bin/env nix shell -i ... because many operating systems only allow one argument in #! lines.</p>
<p>For example, here is a Python script that depends on Python and the prettytable package:</p>

<pre>#! /usr/bin/env nix
#! nix shell github:tomberek/-#python3With.prettytable --command python
import prettytable
# Print a simple table.
t = prettytable.PrettyTable([&quot;N&quot;, &quot;N^2&quot;])
for n in range(1, 10): t.add_row([n, n * n])
print(t)
</pre>
<p>Similarly, the following is a Perl script that specifies that it requires Perl and the HTML::TokeParser::Simple and LWP packages:</p>

<pre>#! /usr/bin/env nix
#! nix shell github:tomberek/-#perlWith.HTMLTokeParserSimple.LWP --command perl -x
use HTML::TokeParser::Simple;
# Fetch nixos.org and print all hrefs.
my $p = HTML::TokeParser::Simple-&gt;new(url =&gt; 'http://nixos.org/');
while (my $token = $p-&gt;get_tag(&quot;a&quot;)) {
    my $href = $token-&gt;get_attr(&quot;href&quot;);
    print &quot;$href\n&quot; if $href;
}
</pre>
<p>Sometimes you need to pass a simple Nix expression to customize a package like Terraform:</p>

<pre>#! /usr/bin/env nix
#! nix shell --impure --expr ``
#! nix with (import (builtins.getFlake ''nixpkgs'') {});
#! nix terraform.withPlugins (plugins: [ plugins.openstack ])
#! nix ``
#! nix --command bash
terraform &quot;$@&quot;
</pre> <p><b>Note</b></p>
<p>You must use double backticks (``) when passing a simple Nix expression in a nix shell shebang.</p> <p>Finally, using the merging of multiple nix shell shebangs the following Haskell script uses a specific branch of Nixpkgs/NixOS (the 21.11 stable branch):</p>

<pre>#!/usr/bin/env nix
#!nix shell --override-input nixpkgs github:NixOS/nixpkgs/nixos-21.11
#!nix github:tomberek/-#haskellWith.download-curl.tagsoup --command runghc
import Network.Curl.Download
import Text.HTML.TagSoup
import Data.Either
import Data.ByteString.Char8 (unpack)
-- Fetch nixos.org and print all hrefs.
main = do
  resp &lt;- openURI &quot;https://nixos.org/&quot;
  let tags = filter (isTagOpenName &quot;a&quot;) $ parseTags $ unpack $ fromRight undefined resp
  let tags' = map (fromAttrib &quot;href&quot;) tags
  mapM_ putStrLn $ filter (/= &quot;&quot;) tags'
</pre>
<p>If you want to be even more precise, you can specify a specific revision of Nixpkgs:</p>

<pre>#!nix shell --override-input nixpkgs github:NixOS/nixpkgs/eabc38219184cc3e04a974fe31857d8e0eac098d
</pre>
<p>You can also use a Nix expression to build your own dependencies. For example, the Python example could have been written as:</p>

<pre>#! /usr/bin/env nix
#! nix shell --impure --file deps.nix -i python
</pre>
<p>where the file deps.nix in the same directory as the #!-script contains:</p>

<pre>with import &lt;nixpkgs&gt; {};
python3.withPackages (ps: with ps; [ prettytable ])
</pre> <h2>Options</h2>
<dl> 
<dt>•</dt> 
<dd><b></b>--command / -c <i>command</i> <i>args</i></dd>
<dd>Command and arguments to be executed, defaulting to $SHELL</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--stdin</dd>
<dd>Read installables from the standard input. No default installable applied.</dd></dl> <h3>Common evaluation options</h3>
<dl> 
<dt>•</dt> 
<dd><b></b>--arg <i>name</i> <i>expr</i></dd>
<dd>Pass the value <i>expr</i> as the argument <i>name</i> to Nix functions.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--arg-from-file <i>name</i> <i>path</i></dd>
<dd>Pass the contents of file <i>path</i> as the argument <i>name</i> to Nix functions.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--arg-from-stdin <i>name</i></dd>
<dd>Pass the contents of stdin as the argument <i>name</i> to Nix functions.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--argstr <i>name</i> <i>string</i></dd>
<dd>Pass the string <i>string</i> as the argument <i>name</i> to Nix functions.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--debugger</dd>
<dd>Start an interactive environment if evaluation fails.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--eval-store <i>store-url</i></dd>
<dd>The <b>URL of the Nix store</b> to use for evaluation, i.e. to store derivations (.drv files) and inputs referenced by them.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--impure</dd>
<dd>Allow access to mutable paths and repositories.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--include / -I <i>path</i></dd>
<dd>Add <i>path</i> to search path entries used to resolve <b>lookup paths</b></dd> 
 
<dd>This option may be given multiple times.</dd> 
 
<dd>Paths added through -I take precedence over the <b></b>nix-path configuration setting and the <b></b>NIX_PATH environment variable.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--override-flake <i>original-ref</i> <i>resolved-ref</i></dd>
<dd>Override the flake registries, redirecting <i>original-ref</i> to <i>resolved-ref</i>.</dd></dl> <h3>Common flake-related options</h3>
<dl> 
<dt>•</dt> 
<dd><b></b>--commit-lock-file</dd>
<dd>Commit changes to the flake’s lock file.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--inputs-from <i>flake-url</i></dd>
<dd>Use the inputs of the specified flake as registry entries.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--no-registries</dd>
<dd>Don’t allow lookups in the flake registries.</dd><dd><b>DEPRECATED</b></dd> 
 
<dd>Use <b></b>--no-use-registries instead.</dd></dl> <dl> 
<dt>•</dt> 
<dd><b></b>--no-update-lock-file</dd>
<dd>Do not allow any updates to the flake’s lock file.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--no-write-lock-file</dd>
<dd>Do not write the flake’s newly generated lock file.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--output-lock-file <i>flake-lock-path</i></dd>
<dd>Write the given lock file instead of flake.lock within the top-level flake.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--override-input <i>input-path</i> <i>flake-url</i></dd>
<dd>Override a specific flake input (e.g. dwarffs/nixpkgs). The input path must not be empty. This implies --no-write-lock-file.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--recreate-lock-file</dd>
<dd>Recreate the flake’s lock file from scratch.</dd><dd><b>DEPRECATED</b></dd> 
 
<dd>Use <b></b>nix flake update instead.</dd></dl> <dl> 
<dt>•</dt> 
<dd><b></b>--reference-lock-file <i>flake-lock-path</i></dd>
<dd>Read the given lock file instead of flake.lock within the top-level flake.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--update-input <i>input-path</i></dd>
<dd>Update a specific flake input (ignoring its previous entry in the lock file).</dd><dd><b>DEPRECATED</b></dd> 
 
<dd>Use <b></b>nix flake update instead.</dd></dl> <h3>Logging-related options</h3>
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
<dd><b></b>--repair</dd>
<dd>During evaluation, rewrite missing or corrupted files in the Nix store. During building, rebuild missing or corrupted store paths.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--version</dd>
<dd>Show version information.</dd></dl> <h3>Options that change environment variables</h3>
<dl> 
<dt>•</dt> 
<dd><b></b>--ignore-env / -i</dd>
<dd>Clear the entire environment, except for those specified with --keep-env-var.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--keep-env-var / -k <i>name</i></dd>
<dd>Keep the environment variable <i>name</i>, when using --ignore-env.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--set-env-var / -s <i>name</i> <i>value</i></dd>
<dd>Sets an environment variable <i>name</i> with <i>value</i>.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--unset-env-var / -u <i>name</i></dd>
<dd>Unset the environment variable <i>name</i>.</dd></dl> <h3>Options that change the interpretation of <b>installables</b></h3>
<dl> 
<dt>•</dt> 
<dd><b></b>--expr <i>expr</i></dd>
<dd>Interpret <b></b><i>installables</i> as attribute paths relative to the Nix expression <i>expr</i>.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--file / -f <i>file</i></dd>
<dd>Interpret <b></b><i>installables</i> as attribute paths relative to the Nix expression stored in <i>file</i>. If <i>file</i> is the character -, then a Nix expression is read from standard input. Implies --impure.</dd></dl> <p><b>Note</b></p>
<p>See <b></b>man nix.conf for overriding configuration settings with command line flags.</p>
