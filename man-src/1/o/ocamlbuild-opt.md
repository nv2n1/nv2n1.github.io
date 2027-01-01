---
title: "ocamlbuild.opt(1)"
name: "ocamlbuild-opt"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ocamlbuild-opt/"
description: "ocamlbuild – The OCaml project compilation tool"
---

<p>ocamlbuild – The OCaml project compilation tool</p>

 <h2>SYNOPSIS</h2>
<p>ocamlbuild [ -Is dir1,... ] [ -libs lib1,... ] [ -lflags flag1,... ] [ -pp flags ] [ -tags tag1,... ] [ -j parallel-jobs ] target.native [ -- arg1 arg2 ... ]</p><pre><code>(same options)</code></pre><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/1-ocamlbuild/">ocamlbuild</a></b>(1) orchestrates the compilation process of your OCaml project. It is similar in function to <b><a href="/docs/linux/man/1-make/">make</a></b>(1) except that it is tailor-made to automatically compile most OCaml projects with very little user input.</p>
<p><b>ocamlbuild</b> should be invoked in the root of a clean project tree (e.g., with no leftover compilation files). Given one or more targets to compile, it scans the required subdirectories to gather information about the various files present, running tools such as <b><a href="/docs/linux/man/1-ocamldep/">ocamldep</a></b>(1) to extract dependency information, and gathering optional files that fine-tune its behaviour. Target names are very significant.</p>
 <h2>TARGET NAMES</h2>
<p><b>ocamlbuild</b> uses a set of target naming conventions to select the kind of objects to produce. Target names are of the form <b>base.extension</b> where <b>base</b> is usually the name of the underlying OCaml module and <b>extension</b> denotes the kind of object to produce from that file -- a byte code executable, a native executable, documentation... Of course extensions such as <b>.cmo,</b> <b>.cma,</b> <b>.cmi...</b> map to their usual counterparts. Here is a list of the most important <b>ocamlbuild</b>-specific extensions:</p>

<dl> 
<dt><b>.native</b></dt> 
<dd>Native code executable  </dd> 
<dt><b>.byte</b></dt> 
<dd>Byte code executable  </dd> 
<dt><b>.inferred.mli</b></dt> 
<dd>Interface inferred with <b>ocamlc</b>-i  </dd> 
<dt><b>.docdir/index.html</b></dt> 
<dd>HTML documentation generated with <b>ocamldoc</b>  </dd>
</dl> <h2>OPTIONS</h2>
<p>The following command-line options are recognized by <b><a href="/docs/linux/man/1-ocamlbuild/">ocamlbuild</a></b>(1).</p>

<dl> 
<dt><b>-version</b></dt> 
<dd>Display the version</dd> 
<dt><b>--version</b></dt> 
<dd>same as -version</dd> 
<dt><b>-vnum</b></dt> 
<dd>Display the version number</dd> 
<dt><b>--vnum</b></dt> 
<dd>same as -vnum</dd> 
<dt><b>-quiet</b></dt> 
<dd>Make as quiet as possible</dd> 
<dt><b>-verbose</b> &lt;level&gt;</dt> 
<dd>Set the verbosity level on a scale from 0 to 8 (included)</dd> 
<dt><b>-documentation</b></dt> 
<dd>Show rules and flags</dd> 
<dt><b>-log</b> &lt;file&gt;</dt> 
<dd>Set log file</dd> 
<dt><b>-no-log</b></dt> 
<dd>No log file</dd> 
<dt><b>-clean</b></dt> 
<dd>Remove build directory and other files, then exit</dd> 
<dt><b>-r</b></dt> 
<dd>Traverse directories by default (true: traverse)</dd> 
<dt><b>-I</b> &lt;path&gt;</dt> 
<dd>Add to include directories</dd> 
<dt><b>-Is</b> &lt;path,...&gt;</dt> 
<dd>(same as above, but accepts a (comma or blank)-separated list)</dd> 
<dt><b>-X</b> &lt;path&gt;</dt> 
<dd>Directory to ignore</dd> 
<dt><b>-Xs</b> &lt;path,...&gt;</dt> 
<dd>(idem)</dd> 
<dt><b>-lib</b> &lt;flag&gt;</dt> 
<dd>Link to this ocaml library</dd> 
<dt><b>-libs</b> &lt;flag,...&gt;</dt> 
<dd>(idem)</dd> 
<dt><b>-mod</b> &lt;module&gt;</dt> 
<dd>Link to this ocaml module</dd> 
<dt><b>-mods</b> &lt;module,...&gt;</dt> 
<dd>(idem)</dd> 
<dt><b>-pkg</b> &lt;package&gt;</dt> 
<dd>Link to this ocaml findlib package</dd> 
<dt><b>-pkgs</b> &lt;package,...&gt;</dt> 
<dd>(idem)</dd> 
<dt><b>-package</b> &lt;package&gt;</dt> 
<dd>(idem)</dd> 
<dt><b>-syntax</b> &lt;syntax&gt;</dt> 
<dd>Specify syntax using ocamlfind</dd> 
<dt><b>-lflag</b> &lt;flag&gt;</dt> 
<dd>Add to ocamlc link flags</dd> 
<dt><b>-lflags</b> &lt;flag,...&gt;</dt> 
<dd>(idem)</dd> 
<dt><b>-cflag</b> &lt;flag&gt;</dt> 
<dd>Add to ocamlc compile flags</dd> 
<dt><b>-cflags</b> &lt;flag,...&gt;</dt> 
<dd>(idem)</dd> 
<dt><b>-docflag</b> &lt;flag&gt;</dt> 
<dd>Add to ocamldoc flags</dd> 
<dt><b>-docflags</b> &lt;flag,...&gt;</dt> 
<dd>(idem)</dd> 
<dt><b>-yaccflag</b> &lt;flag&gt;</dt> 
<dd>Add to ocamlyacc flags</dd> 
<dt><b>-yaccflags</b> &lt;flag,...&gt;</dt> 
<dd>(idem)</dd> 
<dt><b>-lexflag</b> &lt;flag&gt;</dt> 
<dd>Add to ocamllex flags</dd> 
<dt><b>-lexflags</b> &lt;flag,...&gt;</dt> 
<dd>(idem)</dd> 
<dt><b>-ppflag</b> &lt;flag&gt;</dt> 
<dd>Add to ocaml preprocessing flags</dd> 
<dt><b>-pp</b> &lt;flag,...&gt;</dt> 
<dd>(idem)</dd> 
<dt><b>-tag</b> &lt;tag&gt;</dt> 
<dd>Add to default tags</dd> 
<dt><b>-tags</b> &lt;tag,...&gt;</dt> 
<dd>(idem)</dd> 
<dt><b>-plugin-tag</b> &lt;tag&gt;</dt> 
<dd>Use this tag when compiling the myocamlbuild.ml plugin</dd> 
<dt><b>-plugin-tags</b> &lt;tag,...&gt;</dt> 
<dd>(idem)</dd> 
<dt><b>-tag-line</b> &lt;tag&gt;</dt> 
<dd>Use this line of tags (as in _tags)</dd> 
<dt><b>-show-tags</b> &lt;path&gt;</dt> 
<dd>Show tags that applies on that pathname</dd> 
<dt><b>-ignore</b> &lt;module,...&gt;</dt> 
<dd>Don't try to build these modules</dd> 
<dt><b>-no-links</b></dt> 
<dd>Don't make links of produced final targets</dd> 
<dt><b>-no-skip</b></dt> 
<dd>Don't skip modules that are requested by ocamldep but cannot be built</dd> 
<dt><b>-no-hygiene</b></dt> 
<dd>Don't apply sanity-check rules</dd> 
<dt><b>-no-plugin</b></dt> 
<dd>Don't build myocamlbuild.ml</dd> 
<dt><b>-no-stdlib</b></dt> 
<dd>Don't ignore stdlib modules</dd> 
<dt><b>-dont-catch-errors</b></dt> 
<dd>Don't catch and display exceptions (useful to display the call stack)</dd> 
<dt><b>-just-plugin</b></dt> 
<dd>Just build myocamlbuild.ml</dd> 
<dt><b>-byte-plugin</b></dt> 
<dd>Don't use a native plugin but bytecode</dd> 
<dt><b>-plugin-option</b></dt> 
<dd>Use the option only when plugin is run</dd> 
<dt><b>-sanitization-script</b></dt> 
<dd>Change the file name for the generated sanitization script</dd> 
<dt><b>-no-sanitize</b></dt> 
<dd>Do not generate sanitization script</dd> 
<dt><b>-nothing-should-be-rebuilt</b></dt> 
<dd>Fail if something needs to be rebuilt</dd> 
<dt><b>-classic-display</b></dt> 
<dd>Display executed commands the old-fashioned way</dd> 
<dt><b>-use-menhir</b></dt> 
<dd>Use menhir instead of ocamlyacc</dd> 
<dt><b>-use-jocaml</b></dt> 
<dd>Use jocaml compilers instead of ocaml ones</dd> 
<dt><b>-use-ocamlfind</b></dt> 
<dd>Use the 'ocamlfind' wrapper instead of using Findlib directly to determine command-line arguments. Use -no-ocamlfind to disable. Implies -plugin-use-ocamlfind.</dd> 
<dt><b>-no-ocamlfind</b></dt> 
<dd>Don't use ocamlfind. Implies -plugin-no-ocamlfind.</dd> 
<dt><b>-plugin-use-ocamlfind</b></dt> 
<dd>Use the 'ocamlfind' wrapper for building myocamlbuild.ml</dd> 
<dt><b>-plugin-no-ocamlfind</b></dt> 
<dd>Don't use ocamlfind for building myocamlbuild.ml</dd> 
<dt><b>-toolchain</b> &lt;toolchain&gt;</dt> 
<dd>Set the Findlib toolchain to use. The default toolchain is always used for building myocamlbuild.ml.</dd> 
<dt><b>-j</b> &lt;N&gt;</dt> 
<dd>Allow N jobs at once (0 for unlimited)</dd> 
<dt><b>-build-dir</b> &lt;path&gt;</dt> 
<dd>Set build directory (implies no-links)</dd> 
<dt><b>-install-lib-dir</b> &lt;path&gt;</dt> 
<dd>Set the install library directory</dd> 
<dt><b>-install-bin-dir</b> &lt;path&gt;</dt> 
<dd>Set the install binary directory</dd> 
<dt><b>-where</b></dt> 
<dd>Display the install library directory</dd> 
<dt><b>-which</b> &lt;command&gt;</dt> 
<dd>Display path to the tool command</dd> 
<dt><b>-ocamlc</b> &lt;command&gt;</dt> 
<dd>Set the OCaml bytecode compiler</dd> 
<dt><b>-plugin-ocamlc</b> &lt;command&gt;</dt> 
<dd>Set the OCaml bytecode compiler used when building myocamlbuild.ml (only)</dd> 
<dt><b>-ocamlopt</b> &lt;command&gt;</dt> 
<dd>Set the OCaml native compiler</dd> 
<dt><b>-plugin-ocamlopt</b> &lt;command&gt;</dt> 
<dd>Set the OCaml native compiler used when building myocamlbuild.ml (only)</dd> 
<dt><b>-ocamldep</b> &lt;command&gt;</dt> 
<dd>Set the OCaml dependency tool</dd> 
<dt><b>-ocamldoc</b> &lt;command&gt;</dt> 
<dd>Set the OCaml documentation generator</dd> 
<dt><b>-ocamlyacc</b> &lt;command&gt;</dt> 
<dd>Set the ocamlyacc tool</dd> 
<dt><b>-menhir</b> &lt;command&gt;</dt> 
<dd>Set the menhir tool (use it after -use-menhir)</dd> 
<dt><b>-ocamllex</b> &lt;command&gt;</dt> 
<dd>Set the ocamllex tool</dd> 
<dt><b>-ocamlmklib</b> &lt;command&gt;</dt> 
<dd>Set the ocamlmklib tool</dd> 
<dt><b>-ocamlmktop</b> &lt;command&gt;</dt> 
<dd>Set the ocamlmktop tool</dd> 
<dt><b>-ocamlrun</b> &lt;command&gt;</dt> 
<dd>Set the ocamlrun tool</dd> 
<dt><b>--</b></dt> 
<dd>Stop argument processing, remaining arguments are given to the user program</dd> 
<dt><b>-help</b></dt> 
<dd>Display this list of options</dd> 
<dt><b>--help</b></dt> 
<dd>Display this list of options  </dd>
</dl> <h2>SEE ALSO</h2>
<p>The <b>ocamlbuild</b> manual, <b><a href="/docs/linux/man/1-ocaml/">ocaml</a></b>(1), <b><a href="/docs/linux/man/1-make/">make</a></b>(1). <br/> <i>The OCaml user's manual, chapter Batch compilation .</i></p>
