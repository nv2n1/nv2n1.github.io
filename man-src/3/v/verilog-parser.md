---
title: "Verilog::Parser(3)"
name: "verilog-parser"
section: "3"
letter: "v"
url: "/docs/linux/man/3-verilog-parser/"
description: "Verilog::Parser – Parse Verilog language files"
---

<p>Verilog::Parser – Parse Verilog language files</p> <h2>SYNOPSIS</h2>
<pre><code>  use Verilog::Parser;
  my $parser = new Verilog::Parser;
  $string = $parser-&gt;unreadback();
  $line   = $parser-&gt;lineno();
  $parser-&gt;parse($text)
  $parser-&gt;parse_file($filename)</code></pre><h2>DESCRIPTION</h2>
<p>Verilog::Parser will tokenize a Verilog file when the <b>parse()</b> method is called and invoke various callback methods. This is useful for extracting information and editing files while retaining all context. For netlist like extractions, see Verilog::Netlist.</p>
<p>See the &quot;Which Package&quot; section of Verilog::Language if you are unsure which parsing package to use for a new application.</p>
<p>Note the parser allows some constructs that are syntax errors according to the specification (for example &quot;<b>foo.bar</b>(1)++&quot;.) This is done when the parser can't easily detect these cases. It's up to the consumer of the parser to filter out such errors if it cares.</p> <h2>METHODS</h2>
<dl> 
<dt>$parser = Verilog::Parser-&gt;new (args...)</dt> 
<dd>Create a new Parser. <p>Adding &quot;symbol_table =&gt; []&quot; will use the specified symbol table for this parse, and modify the array reference to include those symbols detected by this parse. As the SystemVerilog language requires packages and typedefs to exist before they are referenced, you must pass the same symbol_table to subsequent parses that are for the same compilation scope. The internals of this symbol_table should be considered opaque, as it will change between package versions, and must not be modified by user code.</p> <p>Adding &quot;use_cb_{callback-name} =&gt; 0&quot; will disable the specified callback. By default, all callbacks will be called; disabling callbacks can greatly speed up the parser as a large percentage of time is spent calling between C and Perl to invoke the callbacks. When using this feature, use_unreadback=&gt;0 should be used too, as since whole tokens are skipped, skipping whitespace shouldn't matter either.</p> <p>Adding &quot;use_protected =&gt; 0&quot; will disable callbacks on `protected and &quot;`pragma protect protected&quot; regions, which may improve performance.</p> <p>Adding &quot;use_std =&gt; 1&quot; will add parsing of the SystemVerilog built-in std:: package, or &quot;use_std =&gt; 0&quot; will disable it. If unspecified it is silently included (no callbacks will be involved) when suspected to be necessary.</p> <p>Adding &quot;use_unreadback =&gt; 0&quot; will disable later use of the unreadback method, which may improve performance.</p> <p>Adding &quot;use_vars =&gt; 0&quot; will disable contassign, defparam, pin, var and port callbacks to Verilog::SigParser. This can greatly speed parsing when variable and interconnect information is not required.</p> </dd> 
<dt>$parser-&gt;<b>callback_names()</b></dt> 
<dd>Return an array of callback function names. This may be used to automatically create callbacks for all functions, or to test for different callback functionality between versions of Verilog-Perl.</dd> 
<dt>$parser-&gt;<b>eof()</b></dt> 
<dd>Indicate the end of the input stream. All incomplete tokens will be parsed and all remaining callbacks completed.</dd> 
<dt>$parser-&gt;filename($set)</dt> 
<dd>Return (if $set is undefined) or set current filename.</dd> 
<dt>$parser-&gt;lineno($set)</dt> 
<dd>Return (if $set is undefined) or set current line number.</dd> 
<dt>$parser-&gt;parse($string)</dt> 
<dd>Parse the $string as verilog text. Can be called multiple times. Note not all callbacks may be invoked until the eof method is called.</dd> 
<dt>$parser-&gt;parse_file($filename);</dt> 
<dd>This method can be called to parse text from a file. The argument can be a filename or an already opened file handle. The return value from <b>parse_file()</b> is a reference to the parser object.</dd> 
<dt>$parser-&gt;parse_preproc_file($preproc);</dt> 
<dd>This method can be called to parse preprocessed text from a predeclared Verilog::Preproc object.</dd> 
<dt>$parser-&gt;unreadback($string)</dt> 
<dd>Return any input string from the file that has not been sent to the callback. This will include whitespace and tokens which did not have a callback. (For example comments, if there is no comment callback.) This is useful for recording the entire contents of the input, for preprocessors, pretty-printers, and such. <p>With the optional argument, set the text to be returned with the next unreadback call. See also unreadbackCat, which is much faster.</p> <p>To use this option, &quot;use_unreadback =&gt; 1&quot; must have been passed to the constructor.</p> </dd> 
<dt>$parser-&gt;unreadbackCat($text)</dt> 
<dd>Add text to be returned with the next unreadback call. This is much faster than using &quot;$parser-&gt;unreadback($parser-&gt;unreadback . $text)&quot;.</dd>
</dl> <h2>CALLBACKS</h2>
<p>In order to make the parser do anything interesting, you must make a subclass where you override one or more of the following callback methods as appropriate.</p>
<dl> 
<dt>$self-&gt;attribute($token)</dt> 
<dd>This method is called when any text in (* *) are recognized. The first argument, $token, is the contents of the attribute including the delimiters.</dd> 
<dt>$self-&gt;comment($token)</dt> 
<dd>This method is called when any text in // or /**/ comments are recognized. The first argument, $token, is the contents of the comment including the comment delimiters.</dd> 
<dt>$self-&gt;endparse($token)</dt> 
<dd>This method is called when the file has been completely parsed, at the End-Of-File of the parsed file. It is useful for writing clean up routines.</dd> 
<dt>$self-&gt;keyword($token)</dt> 
<dd>This method is called when any Verilog keyword is recognized. The first argument, $token, is the keyword.</dd> 
<dt>$self-&gt;number($token)</dt> 
<dd>This method is called when any number is recognized. The first argument, $token, is the number. The Verilog::Language::number_value function may be useful for converting a Verilog value to a Perl integer.</dd> 
<dt>$self-&gt;operator($token)</dt> 
<dd>This method is called when any symbolic operator (+, -, etc) is recognized. The first argument, $token, is the operator.</dd> 
<dt>$self-&gt;preproc($token)</dt> 
<dd>This method is called when any Verilog preprocessor `command is recognized. Most of these are handled by the preprocessor, however any unrecognized `defines are passed through. For backward compatibility, if not defined this function will call the symbol callback.</dd> 
<dt>$self-&gt;string($token)</dt> 
<dd>This method is called when any text in double quotes are recognized, or on the text of protected regions. The first argument, $token, is the contents of the string including the quotes.</dd> 
<dt>$self-&gt;symbol($token)</dt> 
<dd>This method is called when any Verilog symbol is recognized. A symbol is considered a non-keyword bare-word. The first argument, $token, is the symbol.</dd> 
<dt>$self-&gt;sysfunc($token)</dt> 
<dd>This method is called when any Verilog $syscall is recognized. The first argument, $token, is the symbol. For backward compatibility, if not defined this function will call the symbol callback.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Here's a simple example which will print every symbol in a verilog file.</p>

<pre>  package MyParser;
  use Verilog::Parser;
  @ISA = qw(Verilog::Parser);
  # parse, parse_file, etc are inherited from Verilog::Parser
  sub new {
      my $class = shift;
      #print &quot;Class $class\n&quot;;
      my $self = $class-&gt;SUPER::new();
      bless $self, $class;
      return $self;
  }
  sub symbol {
      my $self = shift;
      my $token = shift;
      $self-&gt;{symbols}{$token}++;
  }
  sub report {
      my $self = shift;
      foreach my $sym (sort keys %{$self-&gt;{symbols}}) {
         printf &quot;Symbol %-30s occurs %4d times\n&quot;,
         $sym, $self-&gt;{symbols}{$sym};
      }
  }
  package main;
  my $parser = MyParser-&gt;new();
  $parser-&gt;parse_file(shift);
  $parser-&gt;report();
</pre> <h2>BUGS</h2>
<p>This is being distributed as a baseline for future contributions. Don't expect a lot, the Parser is still naive, and there are many awkward cases that aren't covered.</p>
<p>The parser currently assumes the string it is passed ends on a newline boundary. It should be changed to allow arbitrary chunks.</p>
<p>Cell instantiations without any arguments are not supported, an empty set of parenthesis are required. (Use &quot;cell <b>cell()</b>;&quot;, not &quot;cell cell;&quot;.)</p> <h2>DISTRIBUTION</h2>
<p>Verilog-Perl is part of the &lt;https://www.veripool.org/&gt; free Verilog EDA software tool suite. The latest version is available from CPAN and from &lt;https://www.veripool.org/verilog-perl&gt;.</p>
<p>Copyright 2000-2024 by Wilson Snyder. This package is free software; you can redistribute it and/or modify it under the terms of either the GNU Lesser General Public License Version 3 or the Perl Artistic License Version 2.0.</p> <h2>AUTHORS</h2>
<p>Wilson Snyder &lt;wsnyder@wsnyder.org&gt;</p> <h2>SEE ALSO</h2>
<p>Verilog-Perl, Verilog::Preproc, Verilog::SigParser, Verilog::Language, Verilog::Netlist, Verilog::Getopt, vrename, vpassert vppreproc</p>
