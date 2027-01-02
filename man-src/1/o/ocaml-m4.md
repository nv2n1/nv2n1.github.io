---
title: "ocaml.m4(1)"
name: "ocaml-m4"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ocaml-m4/"
description: "ocaml.m4 – Autoconf macros for OCaml"
---

<p>ocaml.m4 – Autoconf macros for OCaml</p> <h2>SUMMARY</h2>
<pre> AC_PROG_OCAML
 AC_PROG_FINDLIB
 AC_PROG_OCAMLLEX
 AC_PROG_OCAMLYACC
 AC_PROG_CAMLP4
 AC_CHECK_OCAML_PKG([name])
 AC_CHECK_OCAML_MODULE(VARIABLE,NAME,MODULE,INCLUDE-PATHS)
 AC_CHECK_OCAML_WORD_SIZE
</pre> <h2>DESCRIPTION</h2>
<p><b>ocaml.m4</b> is a file containing standard, useful autoconf macros for detecting the OCaml, findlib, OCaml packages, and so on in your autoconf-generated ./configure scripts.</p>
<p>To begin using these macros, you will need to copy the &quot;ocaml.m4&quot; file (usually located at &quot;/usr/share/aclocal/ocaml.m4&quot;) to the autoconf macros directory in your project. Normally this is the &quot;m4/&quot; directory in your project, but the directory can be changed using the AC_CONFIG_MACRO_DIR(DIR) directive. If you have just created the &quot;m4/&quot; directory, then you may also need to do:</p>

<pre> aclocal -I m4
</pre>
<p>You can then add any of the macros described below to your &quot;configure.ac&quot; (or &quot;configure.in&quot;). Almost every OCaml project should use &quot;AC_PROG_OCAML&quot; first and probably &quot;AC_PROG_FINDLIB&quot; right after it.</p>
<p>This manual page does not describe how to use autoconf. For that you should read the detailed autoconf info file (&quot;info autoconf&quot;).</p> <h2>AC_PROG_OCAML</h2>
<p>This macro detects which tools of the usual OCaml toolchain are available. It defines and substitutes the following variables:</p>

<pre> OCAMLC          set to the name of the bytecode compiler
                   (eg. &quot;ocamlc&quot; or &quot;ocamlc.opt&quot;), or &quot;no&quot; if
                   no OCaml installation was found
 OCAMLOPT        the name of the native-code compiler, eg. &quot;ocamlopt&quot;,
                   &quot;ocamlopt.opt&quot; or &quot;no&quot;
 OCAMLBEST       &quot;byte&quot; (if only the bytecode compiler is available)
                   or &quot;opt&quot; (if both bytecode and native code compilers
                   are available)
 OCAMLDEP        the name of the dependency resolver, eg. &quot;ocamldep&quot;
 OCAMLMKTOP      the name of ocamlmktop
 OCAMLMKLIB      the name of ocamlmklib
 OCAMLDOC        the name of ocamldoc
 OCAMLBUILD      the name of ocamlbuild
 OCAMLLIB        the OCaml library path (eg. C&lt;/usr/lib/ocaml/&gt;)
 OCAMLVERSION    the compiler version (eg. C&lt;3.11.0&gt;)
</pre> <h3>Detecting if OCaml is installed</h3>
<p>Unlike old versions of these macros, &quot;AC_PROG_OCAML&quot; does <i>not</i> exit if no OCaml installation is detected. Therefore if you want to detect if OCaml is installed you have to do something like this:</p>

<pre> AC_PROG_OCAML
 if test &quot;$OCAMLC&quot; = &quot;no&quot;; then
   AC_MSG_ERROR([You must install the OCaml compiler])
 fi
</pre>
<p>This behaviour and usage pattern are consistent with other macros of the &quot;AC_PROG_*&quot;) family.</p> <h3>Cross-compiling</h3>
<p>If the configure script is invoked for cross-compiling then &quot;AC_PROG_OCAML&quot; will detect the cross-compiler versions of the OCaml compiler, eg. &quot;OCAMLC=i686-pc-mingw32-ocamlc&quot; etc. This happens automatically, and for most purposes you don't need to worry about it.</p> <h2>AC_PROG_FINDLIB</h2>
<p>This macro checks for the presence of the ocamlfind program (part of findlib). It defines and substitutes &quot;OCAMLFIND&quot; to the name of the ocamlfind program, or &quot;no&quot; if not found.</p>
<p>Note that this macro does not fail if ocamlfind is not found. If you want to force the user to install findlib, you should do:</p>

<pre> AC_PROG_FINDLIB
 if test &quot;$OCAMLFIND&quot; = &quot;no&quot;; then
   AC_MSG_ERROR([You must install OCaml findlib (the ocamlfind command)])
 fi
</pre>
<p>See also &quot;AC_CHECK_OCAML_PKG&quot;.</p> <h2>AC_PROG_OCAMLLEX</h2>
<p>This checks for the ocamllex program and sets &quot;OCAMLLEX&quot; to the name of the program (eg. &quot;ocamllex&quot; or &quot;ocamllex.opt&quot;), or &quot;no&quot; if not found.</p> <h2>AC_PROG_OCAMLYACC</h2>
<p>This checks for the ocamlyacc program and sets &quot;OCAMLYACC&quot; to the name of the program, or &quot;no&quot; if not found.</p> <h2>AC_PROG_CAMLP4</h2>
<p>This checks for camlp4, and checks that the version matches the compiler version found previously. It sets &quot;CAMLP4&quot; to the name of the basic camlp4 program, or &quot;no&quot; if not found.</p>
<p>The macro also checks for other tools of the camlp4 suite like camlp4o, camlp4orf, etc. For each of them, a fully capitalized variable is set to the tool name (or &quot;no&quot; if not found); all variable are substituted for when filling .in files. The full list of tools and respective variable names is as follows:</p>

<pre> camlp4        CAMLP4
 camlp4boot    CAMLP4BOOT
 camlp4o       CAMLP4O
 camlp4of      CAMLP4OF
 camlp4oof     CAMLP4OOF
 camlp4orf     CAMLP4ORF
 camlp4prof    CAMLP4PROF
 camlp4r       CAMLP4R
 camlp4rf      CAMLP4RF
</pre> <h2>AC_CHECK_OCAML_PKG</h2>
<p>This is the main macro that can be used to detect the presence of OCaml findlib packages. This macro uses ocamlfind to look up findlib packages (and thus requires that findlib itself has been installed, and that the package has been properly packaged with a META file etc.) If you want to find an OCaml findlib package which hasn't been installed with findlib then you should try using &quot;AC_CHECK_OCAML_MODULE&quot; instead.</p>

<pre> AC_CHECK_OCAML_PKG([name])
</pre>
<p>checks for an OCaml findlib package with the given name. If found, it defines and substitutes the variable &quot;OCAML_PKG_name&quot; where the &quot;name&quot; part is substituted for the package name by replacing all dashes with underscores.</p>
<p>For example,</p>

<pre> AC_CHECK_OCAML_PKG([xml-light])
</pre>
<p>will set &quot;OCAML_PKG_xml_light&quot; to either &quot;xml-light&quot; or &quot;no&quot;.</p>
<p>To have the configure script fail if a package is not installed, do:</p>

<pre> AC_CHECK_OCAML_PKG([foo])
 if test &quot;$OCAML_PKG_foo&quot; = &quot;no&quot;; then
   AC_MSG_ERROR([Please install OCaml findlib module 'foo'.])
 fi
</pre>
<p>In your Makefile.in, use the substitution variable in conjunction with ocamlfind, eg:</p>

<pre> .ml.cmo:
   $(OCAMLFIND) ocamlc -package @OCAML_PKG_foo@ -c $&lt; -o $@
</pre>
<p>Note that also in the substitution variable dashes are replaced with underscores.</p> <h3>Checking for alternative findlib package names</h3>
<p>In the (unlikely) case where the same library corresponds to different findlib package names on different systems, you can improve portability by checking for the alternative names passing a second argument to &quot;AC_CHECK_OCAML_PKG&quot;:</p>

<pre> AC_CHECK_OCAML_PKG(PKGNAME,ALTERNATIVE-NAMES)
</pre>
<p>The behaviour is the same as before if &quot;PKGNAME&quot; is found. Otherwise all names in &quot;ALTERNATIVE-NAMES&quot; are tested in turn as findlib package names. If one is found, it is set as the value set by the macro and substituted in .in files; otherwise &quot;no&quot; is set.</p>
<p>Note that the variable name is determined by &quot;PKGNAME&quot;, while the value depends on the actual alternative name found.</p>
<p>For example, to detect the camlzip findlib package, either called &quot;zip&quot; or &quot;camlzip&quot;, and to store the found value in the &quot;OCAML_PKG_zip&quot; variable you can do in your configure.ac:</p>

<pre> AC_CHECK_OCAML_PKG(zip,camlzip)
</pre>
<p>and have a portable Makefile.in build line such as:</p>

<pre> .ml.cmo:
   $(OCAMLFIND) ocamlc -package @OCAML_PKG_zip@ -c $&lt; -o $@
</pre> <h2>AC_CHECK_OCAML_MODULE(VARIABLE,NAME,MODULE,INCLUDE-PATHS)</h2>
<p>&quot;AC_CHECK_OCAML_MODULE&quot; is the hairier alternative to &quot;AC_CHECK_OCAML_PKG&quot;. You should always use &quot;AC_CHECK_OCAML_PKG&quot; and ocamlfind/findlib if possible.</p>
<p>The parameters are:</p>
<dl> 
<dt>VARIABLE</dt> 
<dd>This is the environment variable that is set. It will either be set to the include path, or to &quot;no&quot; if the module was not found.</dd> 
<dt>NAME</dt> 
<dd>This is the name of the module we are looking for. This parameter is just used for printing messages, and does not affect how the module is found.</dd> 
<dt>MODULE</dt> 
<dd>This should be an OCaml module name, representing the module name being looked up. You can put sub-modules here, eg. &quot;CalendarLib.Date&quot;</dd> 
<dt>INCLUDE-PATHS</dt> 
<dd>This is the default list of include directories to search, eg. &quot;+calendar&quot;</dd>
</dl>
<p>For example, the following code will check for the OCaml Calendar module, and will distinguish between version 1 and version 2 of this module (which have incompatible APIs).</p>

<pre> AC_CHECK_OCAML_PKG(calendar)
 AC_CHECK_OCAML_MODULE(is_calendar2,calendar,[CalendarLib.Date],[+calendar])
</pre>
<p>After the above code has run, variables &quot;OCAML_PKG_calendar&quot; and &quot;is_calendar2&quot; will be set as follows:</p>

<pre> OCAML_PKG_calendar  is_calendar2  Result
 
 yes                 +calendar     Calendar v2 is installed
 yes                 no            Calendar v1 is installed
 no                  no            No Calendar module installed
</pre> <h2>AC_CHECK_OCAML_WORD_SIZE</h2>
<p>This checks the word size of the OCaml compiler, and sets &quot;OCAML_WORD_SIZE&quot; to either 32 or 64.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-autoconf/">autoconf</a></b>(1), &lt;http://ocaml-autoconf.forge.ocamlcore.org&gt;, &lt;http://caml.inria.fr/&gt;</p> <h2>FILES</h2>
<dl> 
<dt>•</dt> 
<dd>/usr/share/aclocal/ocaml.m4</dd>
</dl> <h2>AUTHORS</h2>
<p>Various people have contributed to these macros over many years:</p>
<ul> <li>Olivier Andrieu</li> <li>Jean-Christophe Filliâtre</li> <li>Richard W.M. Jones</li> <li>Georges Mariano</li> <li>Jim Meyering</li> <li>Stefano Zacchiroli</li>
</ul> <h2>LICENSE</h2>
<pre> Copyright © 2009      Richard W.M. Jones
 Copyright © 2009      Stefano Zacchiroli
 Copyright © 2000-2005 Olivier Andrieu
 Copyright © 2000-2005 Jean-Christophe Filliâtre
 Copyright © 2000-2005 Georges Mariano
 
 All rights reserved.
 
 Redistribution and use in source and binary forms, with or without modification,
 are permitted provided that the following conditions are met:
 
 * Redistributions of source code must retain the above copyright notice, this
 list of conditions and the following disclaimer.
 * Redistributions in binary form must reproduce the above copyright notice,
 this list of conditions and the following disclaimer in the documentation
 and/or other materials provided with the distribution.
 * The names of the contributors may not be used to endorse or promote
 products derived from this software without specific prior written
 permission.
 
 THIS SOFTWARE IS PROVIDED BY THE REGENTS AND CONTRIBUTORS ''AS IS'' AND ANY
 EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED
 WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
 DISCLAIMED. IN NO EVENT SHALL THE REGENTS OR CONTRIBUTORS BE LIABLE FOR ANY
 DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES
 (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES;
 LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON
 ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
 (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS
 SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
</pre> <h2>REPORTING BUGS</h2>
<p>Please report bugs to the authors at the project page: &lt;http://forge.ocamlcore.org/projects/ocaml-autoconf/&gt;, using the forge bug tracker &lt;http://forge.ocamlcore.org/tracker/?group_id=69&gt;.</p>
