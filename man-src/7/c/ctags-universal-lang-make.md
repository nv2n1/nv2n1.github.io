---
title: "ctags-universal-lang-make(7)"
name: "ctags-universal-lang-make"
section: "7"
letter: "c"
url: "/docs/linux/man/7-ctags-universal-lang-make/"
description: "ctags-lang-make – Random notes about tagging Make source code with Universal Ctags"
---

<p>ctags-lang-make - Random notes about tagging Make source code with Universal Ctags</p> <h2>SYNOPSIS</h2>
<pre><code>ctags ... --languages=+Make ...
ctags ... --language-force=Make ...
ctags ... --map-Make=+([Mm]akefile) --map-Make=+(GNUmakefile) ...
ctags ... --map-Make=+.mak --map-Make=+.mk ...</code></pre><h2>DESCRIPTION</h2>
<p>This parser extracts macro and target definitions. It also extracts included files as references.</p> <h3>Examples</h3>
<p>&quot;input.mak&quot;</p> 
<pre>-include base.mak
SRC = hello.c
all: hello
hello: hello.o
hello.o: hello.c
$(CC) -c $(CFLAGS) $(CPPFLAGS) $&lt;
</pre>
<p>&quot;output.tags&quot; with &quot;--options=NONE --extras=+r --fields=+KlrE -o - input.mak&quot;</p> 
<pre>SRC  input.mak       /^SRC = hello.c$/;&quot;     macro   language:Make   roles:def
all  input.mak       /^all: hello$/;&quot;        target  language:Make   roles:def
base.mak     input.mak       /^-include base.mak$/;&quot; makefile        language:Make   roles:optional  extras:reference
hello        input.mak       /^hello: hello.o$/;&quot;    target  language:Make   roles:def
hello.o      input.mak       /^hello.o: hello.c$/;&quot;  target  language:Make   roles:def
</pre>
<h2>EXTRACTING CPP MACRO DEFINTIONS DEFINED WITH -DFOO</h2>
<p>With <b>-D</b> option in a C compiler like gcc, a programmer can define a macro outside C source files. The options appears on a Makefile frequently. For an example:</p> 
<pre>CPPFLAGS = -DDEBUG
</pre>
<p>The Make parser has heuristics [DINMAKE] for extracting the macros defined with the option. With enabling <b>CppDef</b> extra, you can turn on the heuristics.</p> <h3>Examples</h3>
<p>&quot;input.mak&quot;</p> 
<pre>-include base.mak
CFLAGS = -g -O2
CPPFLAGS = -DOUTPUT=stdout
SRC = hello.c
all: hello
hello: hello.o
hello.o: hello.c
$(CC) -c $(CFLAGS) $(CPPFLAGS) $&lt;
</pre>
<p>&quot;output.tags&quot; with &quot;--options=NONE --extras-Make=+{CppDef} --fields=+KlE -o - input.mak&quot;</p> 
<pre>CFLAGS       input.mak       /^CFLAGS = -g -O2$/;&quot;   macro   language:Make
CPPFLAGS     input.mak       /^CPPFLAGS = -DOUTPUT=stdout$/;&quot;        macro   language:Make
OUTPUT       input.mak       /^CPPFLAGS = -DOUTPUT=stdout$/;&quot;        macro   language:CPreProcessor  extras:CppDef
SRC  input.mak       /^SRC = hello.c$/;&quot;     macro   language:Make
all  input.mak       /^all: hello$/;&quot;        target  language:Make
hello        input.mak       /^hello: hello.o$/;&quot;    target  language:Make
hello.o      input.mak       /^hello.o: hello.c$/;&quot;  target  language:Make
</pre>
<h2>VERSIONS</h2> <h3>Change since &quot;0.0&quot;</h3> <dl> 
<dt>•</dt> 
<dd>New extra <b>CppDef</b> [DINMAKE]</dd>
</dl><h2>SEE ALSO</h2>
<p>ctags(1)</p>
<dl> 
<dt>[DINMAKE]</dt> 
<dd>CONFIG_X86_X32_ABI is not visible (defined in Makefile, not C or Kconfig) &lt;https://github.com/bootlin/elixir/issues/221&gt; (&lt;https://github.com/bootlin/elixir/issues/221&gt;)</dd>
</dl>
