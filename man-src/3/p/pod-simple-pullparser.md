---
title: "Pod::Simple::PullParser(3)"
name: "pod-simple-pullparser"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-simple-pullparser/"
description: "Pod::Simple::PullParser – a pull-parser interface to parsing Pod"
---

<p>Pod::Simple::PullParser -- a pull-parser interface to parsing Pod</p> <h2>SYNOPSIS</h2>
<pre><code> my $parser = SomePodProcessor-&gt;new;
 $parser-&gt;set_source( "whatever.pod" );
 $parser-&gt;run;</code></pre><p>Or:</p><pre><code> my $parser = SomePodProcessor-&gt;new;
 $parser-&gt;set_source( $some_filehandle_object );
 $parser-&gt;run;</code></pre><p>Or:</p><pre><code> my $parser = SomePodProcessor-&gt;new;
 $parser-&gt;set_source( \$document_source );
 $parser-&gt;run;</code></pre><p>Or:</p><pre><code> my $parser = SomePodProcessor-&gt;new;
 $parser-&gt;set_source( \@document_lines );
 $parser-&gt;run;</code></pre><p>And elsewhere:</p><pre><code> require 5;
 package SomePodProcessor;
 use strict;
 use base qw(Pod::Simple::PullParser);
 sub run {
   my $self = shift;
  Token:
   while(my $token = $self-&gt;get_token) {
     ...process each token...
   }
 }</code></pre><h2>DESCRIPTION</h2>
<p>This class is for using Pod::Simple to build a Pod processor -- but one that uses an interface based on a stream of token objects, instead of based on events.</p>
<p>This is a subclass of Pod::Simple and inherits all its methods.</p>
<p>A subclass of Pod::Simple::PullParser should define a &quot;run&quot; method that calls &quot;$token = $parser-&gt;get_token&quot; to pull tokens.</p>
<p>See the source for Pod::Simple::RTF for an example of a formatter that uses Pod::Simple::PullParser.</p> <h2>METHODS</h2>
<dl> 
<dt>my $token = $parser-&gt;get_token</dt> 
<dd>This returns the next token object (which will be of a subclass of Pod::Simple::PullParserToken), or undef if the parser-stream has hit the end of the document.</dd> 
<dt>$parser-&gt;unget_token( $token )</dt> 
 
<dt>$parser-&gt;unget_token( $token1, $token2, ... )</dt> 
<dd>This restores the token object(s) to the front of the parser stream.</dd>
</dl>
<p>The source has to be set before you can parse anything. The lowest-level way is to call &quot;set_source&quot;:</p>
<dl> 
<dt>$parser-&gt;set_source( $filename )</dt> 
 
<dt>$parser-&gt;set_source( $filehandle_object )</dt> 
 
<dt>$parser-&gt;set_source( \$document_source )</dt> 
 
<dt>$parser-&gt;set_source( \@document_lines )</dt> 

</dl>
<p>Or you can call these methods, which Pod::Simple::PullParser has defined to work just like Pod::Simple's same-named methods:</p>
<dl> 
<dt>$parser-&gt;parse_file(...)</dt> 
 
<dt>$parser-&gt;parse_string_document(...)</dt> 
 
<dt>$parser-&gt;filter(...)</dt> 
 
<dt>$parser-&gt;parse_from_file(...)</dt> 

</dl>
<p>For those to work, the Pod-processing subclass of Pod::Simple::PullParser has to have defined a $parser-&gt;run method -- so it is advised that all Pod::Simple::PullParser subclasses do so. See the Synopsis above, or the source for Pod::Simple::RTF.</p>
<p>Authors of formatter subclasses might find these methods useful to call on a parser object that you haven't started pulling tokens from yet:</p>
<dl> 
<dt>my $title_string = $parser-&gt;get_title</dt> 
<dd>This tries to get the title string out of $parser, by getting some tokens, and scanning them for the title, and then ungetting them so that you can process the token-stream from the beginning. <p>For example, suppose you have a document that starts out:</p>  <pre>  =head1 NAME
  Hoo::Boy::Wowza -- Stuff B&lt;wow&gt; yeah!
    </pre> <p>$parser-&gt;get_title on that document will return &quot;Hoo::Boy::Wowza -- Stuff wow yeah!&quot;. If the document starts with:</p>  <pre>  =head1 Name
  Hoo::Boy::W00t -- Stuff B&lt;w00t&gt; yeah!
    </pre> <p>Then you'll need to pass the &quot;nocase&quot; option in order to recognize &quot;Name&quot;:</p>  <pre>  $parser-&gt;get_title(nocase =&gt; 1);
    </pre> <p>In cases where get_title can't find the title, it will return empty-string (&quot;&quot;).</p> </dd> 
<dt>my $title_string = $parser-&gt;get_short_title</dt> 
<dd>This is just like get_title, except that it returns just the modulename, if the title seems to be of the form &quot;SomeModuleName -- description&quot;. <p>For example, suppose you have a document that starts out:</p>  <pre>  =head1 NAME
  Hoo::Boy::Wowza -- Stuff B&lt;wow&gt; yeah!
    </pre> <p>then $parser-&gt;get_short_title on that document will return &quot;Hoo::Boy::Wowza&quot;.</p> <p>But if the document starts out:</p>  <pre>  =head1 NAME
  Hooboy, stuff B&lt;wow&gt; yeah!
    </pre> <p>then $parser-&gt;get_short_title on that document will return &quot;Hooboy, stuff wow yeah!&quot;. If the document starts with:</p>  <pre>  =head1 Name
  Hoo::Boy::W00t -- Stuff B&lt;w00t&gt; yeah!
    </pre> <p>Then you'll need to pass the &quot;nocase&quot; option in order to recognize &quot;Name&quot;:</p>  <pre>  $parser-&gt;get_short_title(nocase =&gt; 1);
    </pre> <p>If the title can't be found, then get_short_title returns empty-string (&quot;&quot;).</p> </dd> 
<dt>$author_name = $parser-&gt;get_author</dt> 
<dd>This works like get_title except that it returns the contents of the &quot;=head1 AUTHOR\n\nParagraph...\n&quot; section, assuming that that section isn't terribly long. To recognize a &quot;=head1 Author\n\nParagraph\n&quot; section, pass the &quot;nocase&quot; option:  <pre>  $parser-&gt;get_author(nocase =&gt; 1);
    </pre> <p>(This method tolerates &quot;AUTHORS&quot; instead of &quot;AUTHOR&quot; too.)</p> </dd> 
<dt>$description_name = $parser-&gt;get_description</dt> 
<dd>This works like get_title except that it returns the contents of the &quot;=head1 DESCRIPTION\n\nParagraph...\n&quot; section, assuming that that section isn't terribly long. To recognize a &quot;=head1 Description\n\nParagraph\n&quot; section, pass the &quot;nocase&quot; option:  <pre>  $parser-&gt;get_description(nocase =&gt; 1);
    </pre> </dd> 
<dt>$version_block = $parser-&gt;get_version</dt> 
<dd>This works like get_title except that it returns the contents of the &quot;=head1 VERSION\n\n[BIG BLOCK]\n&quot; block. Note that this does NOT return the module's $VERSION!! To recognize a &quot;=head1 Version\n\n[BIG BLOCK]\n&quot; section, pass the &quot;nocase&quot; option:  <pre>  $parser-&gt;get_version(nocase =&gt; 1);
    </pre> </dd>
</dl> <h2>NOTE</h2>
<p>You don't actually <i>have</i> to define a &quot;run&quot; method. If you're writing a Pod-formatter class, you should define a &quot;run&quot; just so that users can call &quot;parse_file&quot; etc, but you don't <i>have</i> to.</p>
<p>And if you're not writing a formatter class, but are instead just writing a program that does something simple with a Pod::PullParser object (and not an object of a subclass), then there's no reason to bother subclassing to add a &quot;run&quot; method.</p> <h2>SEE ALSO</h2>
<p>Pod::Simple</p>
<p>Pod::Simple::PullParserToken -- and its subclasses Pod::Simple::PullParserStartToken, Pod::Simple::PullParserTextToken, and Pod::Simple::PullParserEndToken.</p>
<p>HTML::TokeParser, which inspired this.</p> <h2>SUPPORT</h2>
<p>Questions or discussion about POD and Pod::Simple should be sent to the pod-people@perl.org mail list. Send an empty email to pod-people-subscribe@perl.org to subscribe.</p>
<p>This module is managed in an open GitHub repository, &lt;https://github.com/perl-pod/pod-simple/&gt;. Feel free to fork and contribute, or to clone &lt;https://github.com/perl-pod/pod-simple.git&gt; and send patches!</p>
<p>Patches against Pod::Simple are welcome. Please send bug reports to &lt;bug-pod-simple@rt.cpan.org&gt;.</p> <h2>COPYRIGHT AND DISCLAIMERS</h2>
<p>Copyright (c) 2002 Sean M. Burke.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Pod::Simple was created by Sean M. Burke &lt;sburke@cpan.org&gt;. But don't bother him, he's retired.</p>
<p>Pod::Simple is maintained by:</p>
<ul> <li>Allison Randal &quot;allison@perl.org&quot;</li> <li>Hans Dieter Pearcey &quot;hdp@cpan.org&quot;</li> <li>David E. Wheeler &quot;dwheeler@cpan.org&quot;</li>
</ul>
