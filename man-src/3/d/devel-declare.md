---
title: "Devel::Declare(3)"
name: "devel-declare"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-declare/"
description: "Devel::Declare – (DEPRECATED) Adding keywords to perl, in perl"
---

<p>Devel::Declare – (DEPRECATED) Adding keywords to perl, in perl</p> <h2>SYNOPSIS</h2>
<pre><code>  use Method::Signatures;
  # or ...
  use MooseX::Declare;
  # etc.
  # Use some new and exciting syntax like:
  method hello (Str :$who, Int :$age where { $_ &gt; 0 }) {
    $self-&gt;say("Hello ${who}, I am ${age} years old!");
  }</code></pre><h2>DESCRIPTION</h2>
<p>Devel::Declare can install subroutines called declarators which locally take over Perl's parser, allowing the creation of new syntax.</p>
<p>This document describes how to create a simple declarator.</p> <h2>WARNING</h2>
<p><b>Warning:</b> Devel::Declare is a giant bag of crack originally implemented by mst with the goal of upsetting the perl core developers so much by its very existence that they implemented proper keyword handling in the core.</p>
<p>As of perl5 version 14, this goal has been achieved, and modules such as Devel::CallParser, Function::Parameters, and Keyword::Simple provide mechanisms to mangle perl syntax that don't require hallucinogenic drugs to interpret the error messages they produce.</p>
<p>If you are using something that uses Devel::Declare, please for the love of kittens use something else:</p>
<ul> <li>Instead of TryCatch, use Try::Tiny</li> <li>Instead of Method::Signatures, use real subroutine signatures (requires perl 5.22) or Moops</li>
</ul> <h2>USAGE</h2>
<p>We'll demonstrate the usage of &quot;Devel::Declare&quot; with a motivating example: a new &quot;method&quot; keyword, which acts like the builtin &quot;sub&quot;, but automatically unpacks $self and the other arguments.</p>

<pre>  package My::Methods;
  use Devel::Declare;
</pre> <h3>Creating a declarator with &quot;setup_for&quot;</h3>
<p>You will typically create</p>

<pre>  sub import {
    my $class = shift;
    my $caller = caller;
    Devel::Declare-&gt;setup_for(
        $caller,
        { method =&gt; { const =&gt; \&amp;parser } }
    );
    no strict 'refs';
    *{$caller.'::method'} = sub (&amp;) {};
  }
</pre>
<p>Starting from the end of this import routine, you'll see that we're creating a subroutine called &quot;method&quot; in the caller's namespace. Yes, that's just a normal subroutine, and it does nothing at all (yet!) Note the prototype &quot;(&amp;)&quot; which means that the caller would call it like so:</p>

<pre>    method {
        my ($self, $arg1, $arg2) = @_;
        ...
    }
</pre>
<p>However we want to be able to call it like this</p>

<pre>    method foo ($arg1, $arg2) {
        ...
    }
</pre>
<p>That's why we call &quot;setup_for&quot; above, to register the declarator 'method' with a custom parser, as per the next section. It acts on an optype, usually 'const' as above. (Other valid values are 'check' and 'rv2cv').</p>
<p>For a simpler way to install new methods, see also Devel::Declare::MethodInstaller::Simple</p> <h3>Writing a parser subroutine</h3>
<p>This subroutine is called at <i>compilation</i> time, and allows you to read the custom syntaxes that we want (in a syntax that may or may not be valid core Perl 5) and munge it so that the result will be parsed by the &quot;perl&quot; compiler.</p>
<p>For this example, we're defining some globals for convenience:</p>

<pre>    our ($Declarator, $Offset);
</pre>
<p>Then we define a parser subroutine to handle our declarator. We'll look at this in a few chunks.</p>

<pre>    sub parser {
      local ($Declarator, $Offset) = @_;
</pre>
<p>&quot;Devel::Declare&quot; provides some very low level utility methods to parse character strings. We'll define some useful higher level routines below for convenience, and we can use these to parse the various elements in our new syntax.</p>
<p>Notice how our parser subroutine is invoked at compile time, when the &quot;perl&quot; parser is pointed just <i>before</i> the declarator name.</p>

<pre>      skip_declarator;          # step past 'method'
      my $name = strip_name;    # strip out the name 'foo', if present
      my $proto = strip_proto;  # strip out the prototype '($arg1, $arg2)', if present
</pre>
<p>Now we can prepare some code to 'inject' into the new subroutine. For example we might want the method as above to have &quot;my ($self, $arg1, $arg2) = @_&quot; injected at the beginning of it. We also do some clever stuff with scopes that we'll look at shortly.</p>

<pre>      my $inject = make_proto_unwrap($proto);
      if (defined $name) {
        $inject = scope_injector_call().$inject;
      }
      inject_if_block($inject);
</pre>
<p>We've now managed to change &quot;method ($arg1, $arg2) { ... }&quot; into &quot;method { injected_code; ... }&quot;. This will compile... but we've lost the name of the method!</p>
<p>In a cute (or horrifying, depending on your perspective) trick, we temporarily change the definition of the subroutine &quot;method&quot; itself, to specialise it with the $name we stripped, so that it assigns the code block to that name.</p>
<p>Even though the <i>next</i> time &quot;method&quot; is compiled, it will be redefined again, &quot;perl&quot; caches these definitions in its parse tree, so we'll always get the right one!</p>
<p>Note that we also handle the case where there was no name, allowing an anonymous method analogous to an anonymous subroutine.</p>

<pre>      if (defined $name) {
        $name = join('::', Devel::Declare::get_curstash_name(), $name)
          unless ($name =~ /::/);
        shadow(sub (&amp;) { no strict 'refs'; *{$name} = shift; });
      } else {
        shadow(sub (&amp;) { shift });
      }
    }
</pre> <h3>Parser utilities in detail</h3>
<p>For simplicity, we're using global variables like $Offset in these examples. You may prefer to look at Devel::Declare::Context::Simple, which encapsulates the context much more cleanly.</p>
<p><i>&quot;skip_declarator&quot;</i><i></i></p>
<p>This simple parser just moves across a 'token'. The common case is to skip the declarator, i.e. to move to the end of the string 'method' and before the prototype and code block.</p>

<pre>    sub skip_declarator {
      $Offset += Devel::Declare::toke_move_past_token($Offset);
    }
</pre>
<p>&quot;toke_move_past_token&quot;</p>
<p>This builtin parser simply moves past a 'token' (matching &quot;/[a-zA-Z_]\w*/&quot;) It takes an offset into the source document, and skips past the token. It returns the number of characters skipped.</p>
<p><i>&quot;strip_name&quot;</i><i></i></p>
<p>This parser skips any whitespace, then scans the next word (again matching a 'token'). We can then analyse the current line, and manipulate it (using pure Perl). In this case we take the name of the method out, and return it.</p>

<pre>    sub strip_name {
      skipspace;
      if (my $len = Devel::Declare::toke_scan_word($Offset, 1)) {
        my $linestr = Devel::Declare::get_linestr();
        my $name = substr($linestr, $Offset, $len);
        substr($linestr, $Offset, $len) = '';
        Devel::Declare::set_linestr($linestr);
        return $name;
      }
      return;
    }
</pre>
<p>&quot;toke_scan_word&quot;</p>
<p>This builtin parser, given an offset into the source document, matches a 'token' as above but does not skip. It returns the length of the token matched, if any.</p>
<p>&quot;get_linestr&quot;</p>
<p>This builtin returns the full text of the current line of the source document.</p>
<p>&quot;set_linestr&quot;</p>
<p>This builtin sets the full text of the current line of the source document. Beware that injecting a newline into the middle of the line is likely to fail in surprising ways. Generally, Perl's parser can rely on the `current line' actually being only a single line. Use other kinds of whitespace instead, in the code that you inject.</p>
<p><i>&quot;skipspace&quot;</i><i></i></p>
<p>This parser skips whitsepace.</p>

<pre>    sub skipspace {
      $Offset += Devel::Declare::toke_skipspace($Offset);
    }
</pre>
<p>&quot;toke_skipspace&quot;</p>
<p>This builtin parser, given an offset into the source document, skips over any whitespace, and returns the number of characters skipped.</p>
<p><i>&quot;strip_proto&quot;</i><i></i></p>
<p>This is a more complex parser that checks if it's found something that starts with '(' and returns everything till the matching ')'.</p>

<pre>    sub strip_proto {
      skipspace;
      my $linestr = Devel::Declare::get_linestr();
      if (substr($linestr, $Offset, 1) eq '(') {
        my $length = Devel::Declare::toke_scan_str($Offset);
        my $proto = Devel::Declare::get_lex_stuff();
        Devel::Declare::clear_lex_stuff();
        $linestr = Devel::Declare::get_linestr();
        substr($linestr, $Offset, $length) = '';
        Devel::Declare::set_linestr($linestr);
        return $proto;
      }
      return;
    }
</pre>
<p>&quot;toke_scan_str&quot;</p>
<p>This builtin parser uses Perl's own parsing routines to match a &quot;stringlike&quot; expression. Handily, this includes bracketed expressions (just think about things like &quot;q(this is a quote)&quot;).</p>
<p>Also it Does The Right Thing with nested delimiters (like &quot;q(this (is (a) quote))&quot;).</p>
<p>It returns the effective length of the expression matched. Really, what it returns is the difference in position between where the string started, within the buffer, and where it finished. If the string extended across multiple lines then the contents of the buffer may have been completely replaced by the new lines, so this position difference is not the same thing as the actual length of the expression matched. However, because moving backward in the buffer causes problems, the function arranges for the effective length to always be positive, padding the start of the buffer if necessary.</p>
<p>Use &quot;get_lex_stuff&quot; to get the actual matched text, the content of the string. Because of the behaviour around multiline strings, you can't reliably get this from the buffer. In fact, after the function returns, you can't rely on any content of the buffer preceding the end of the string.</p>
<p>If the string being scanned is not well formed (has no closing delimiter), &quot;toke_scan_str&quot; returns &quot;undef&quot;. In this case you cannot rely on the contents of the buffer.</p>
<p>&quot;get_lex_stuff&quot;</p>
<p>This builtin returns what was matched by &quot;toke_scan_str&quot;. To avoid segfaults, you should call &quot;clear_lex_stuff&quot; immediately afterwards.</p> <h3>Munging the subroutine</h3>
<p>Let's look at what we need to do in detail.</p>
<p><i>&quot;make_proto_unwrap&quot;</i><i></i></p>
<p>We may have defined our method in different ways, which will result in a different value for our prototype, as parsed above. For example:</p>

<pre>    method foo         {  # undefined
    method foo ()      {  # ''
    method foo ($arg1) {  # '$arg1'
</pre>
<p>We deal with them as follows, and return the appropriate &quot;my ($self, ...) = @_;&quot; string.</p>

<pre>    sub make_proto_unwrap {
      my ($proto) = @_;
      my $inject = 'my ($self';
      if (defined $proto) {
        $inject .= &quot;, $proto&quot; if length($proto);
        $inject .= ') = @_; ';
      } else {
        $inject .= ') = shift;';
      }
      return $inject;
    }
</pre>
<p><i>&quot;inject_if_block&quot;</i><i></i></p>
<p>Now we need to inject it after the opening '{' of the method body. We can do this with the building blocks we defined above like &quot;skipspace&quot; and &quot;get_linestr&quot;.</p>

<pre>    sub inject_if_block {
      my $inject = shift;
      skipspace;
      my $linestr = Devel::Declare::get_linestr;
      if (substr($linestr, $Offset, 1) eq '{') {
        substr($linestr, $Offset+1, 0) = $inject;
        Devel::Declare::set_linestr($linestr);
      }
    }
</pre>
<p><i>&quot;scope_injector_call&quot;</i><i></i></p>
<p>We want to be able to handle both named and anonymous methods. i.e.</p>

<pre>    method foo () { ... }
    my $meth = method () { ... };
</pre>
<p>These will then get rewritten as</p>

<pre>    method { ... }
    my $meth = method { ... };
</pre>
<p>where 'method' is a subroutine that takes a code block. Spot the problem? The first one doesn't have a semicolon at the end of it! Unlike 'sub' which is a builtin, this is just a normal statement, so we need to terminate it. Luckily, using &quot;B::Hooks::EndOfScope&quot;, we can do this!</p>

<pre>  use B::Hooks::EndOfScope;
</pre>
<p>We'll add this to what gets 'injected' at the beginning of the method source.</p>

<pre>  sub scope_injector_call {
    return ' BEGIN { MethodHandlers::inject_scope }; ';
  }
</pre>
<p>So at the beginning of every method, we are passing a callback that will get invoked at the <i>end</i> of the method's compilation... i.e. exactly then the closing '}' is compiled.</p>

<pre>  sub inject_scope {
    on_scope_end {
      my $linestr = Devel::Declare::get_linestr;
      my $offset = Devel::Declare::get_linestr_offset;
      substr($linestr, $offset, 0) = ';';
      Devel::Declare::set_linestr($linestr);
    };
  }
</pre> <h3>Shadowing each method.</h3>
<p><i>&quot;shadow&quot;</i><i></i></p>
<p>We override the current definition of 'method' using &quot;shadow&quot;.</p>

<pre>    sub shadow {
      my $pack = Devel::Declare::get_curstash_name;
      Devel::Declare::shadow_sub(&quot;${pack}::${Declarator}&quot;, $_[0]);
    }
</pre>
<p>For a named method we invoked like this:</p>

<pre>    shadow(sub (&amp;) { no strict 'refs'; *{$name} = shift; });
</pre>
<p>So in the case of a &quot;method foo { ... }&quot;, this call would redefine &quot;method&quot; to be a subroutine that exports 'sub foo' as the (munged) contents of &quot;{...}&quot;.</p>
<p>The case of an anonymous method is also cute:</p>

<pre>    shadow(sub (&amp;) { shift });
</pre>
<p>This means that</p>

<pre>    my $meth = method () { ... };
</pre>
<p>is rewritten with &quot;method&quot; taking the codeblock, and returning it as is to become the value of $meth.</p>
<p>&quot;get_curstash_name&quot;</p>
<p>This returns the package name <i>currently being compiled</i>.</p>
<p>&quot;shadow_sub&quot;</p>
<p>Handles the details of redefining the subroutine.</p> <h2>SEE ALSO</h2>
<p>One of the best ways to learn &quot;Devel::Declare&quot; is still to look at modules that use it:</p>
<p>&lt;http://cpants.perl.org/dist/used_by/Devel-Declare&gt;.</p> <h2>AUTHORS</h2>
<p>Matt S Trout - &lt;mst@shadowcat.co.uk&gt; - original author</p>
<p>Company: http://www.shadowcat.co.uk/ Blog: http://chainsawblues.vox.com/</p>
<p>Florian Ragwitz &lt;rafl@debian.org&gt; - maintainer</p>
<p>osfameron &lt;osfameron@cpan.org&gt; - first draft of documentation</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This library is free software under the same terms as perl itself</p>
<p>Copyright (c) 2007, 2008, 2009 Matt S Trout</p>
<p>Copyright (c) 2008, 2009 Florian Ragwitz</p>
<p>stolen_chunk_of_toke.c based on toke.c from the perl core, which is</p>
<p>Copyright (C) 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, by Larry Wall and others</p>
