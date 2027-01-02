---
title: "Regexp::Log(3)"
name: "regexp-log"
section: "3"
letter: "r"
url: "/docs/linux/man/3-regexp-log/"
description: "Regexp::Log – A base class for log files regexp builders"
---

<p>Regexp::Log – A base class for log files regexp builders</p> <h2>SYNOPSIS</h2>
<pre><code>    my $foo = Regexp::Log::Foo-&gt;new(
        format  =&gt; 'custom %a %b %c/%d',
        capture =&gt; [qw( host code )],
    );
    # the format() and capture() methods can be used to set or get
    $foo-&gt;format('custom %g %e %a %w/%s %c');
    $foo-&gt;capture(qw( host code ));
    # this is necessary to know in which order
    # we will receive the captured fields from the regexp
    my @fields = $foo-&gt;capture;
    # the all-powerful capturing regexp :-)
    my $re = $foo-&gt;regexp;
    while (&lt;&gt;) {
        my %data;
        @data{@fields} = /$re/;    # no need for /o, it's a compiled regexp
        # now munge the fields
        ...
    }</code></pre><h2>DESCRIPTION</h2>
<p>Regexp::Log is a base class for a variety of modules that generate regular expressions for performing the usual data munging tasks on log files that cannot be simply <b>split()</b>.</p>
<p>The goal of this module family is to compute regular expressions based on the configuration string of the log.</p>
<p>Please note that there is <i>nothing useful</i> you can do with Regexp::Log! Use one of its derived classes!</p> <h2>METHODS</h2>
<p>The following methods are available, and form the general API for the derived classes.</p>
<p>Please note that all the accessors return the new value, if used to set.</p>
<dl> 
<dt>new( %args )</dt> 
<dd>Return a new Regexp::Log object. A list of key-value pairs can be given to initialise the object. <p>The default arguments are:</p>  <pre> format      - the format of the log line
 capture     - the name of the fields to capture with the regexp
               (given as an array ref)
 comments    - leave the (?#=name) ... (?#!name) comments in the regexp
 anchor_line - include begin (^) and end ($) anchor in the regexp
 modifiers   - include the modifiers into regexp
    </pre> <p>Other arguments (and the corresponding accessors) can be defined in derived classes.</p> </dd> 
<dt>format( $formatstring )</dt> 
<dd>This accessor sets or gets the format string used as a template to generate the log-matching regexp. This is usually the configuration line of the log-generating software.</dd> 
<dt>capture( @fields )</dt> 
<dd>Add the elements of @fields to the list of fields that the regular expression should capture (if possible). <p>The method returns the list of actually captured fields, <b>in the same</b> <b>order as the regular expression captures</b>.</p> <p>The special tags &quot;:none&quot; and &quot;:all&quot; can be used to capture none or all of the fields. &quot;:none&quot; can also be used to reset a capture list, as shown in the following example:</p>  <pre>    my $log = Regexp::Log::Foo-&gt;new( format =&gt; $format );
    # create a regexp that will capture gmttime and host
    $log-&gt;capture(qw( gmttime host ));
    my $re1 = $log-&gt;regexp;    # captures gmttime and host
    # add username to the list of captured fields
    $log-&gt;capture(qw( username ));
    my $re2 = $log-&gt;regexp;    # captures gmttime, host and username
    # start afresh and capture username and uri
    $log-&gt;capture(qw( :none username uri ));
    my $re3 = $log-&gt;regexp;    # captures username and uri
    </pre> <p>When used to set, this method returns the <i>new</i> list of captured fields, in capture order.</p> </dd> 
<dt>regexp( )</dt> 
<dd>Return a computed regular expression, computed from the data given to the Regexp::Log object, and ready to be used in a script.</dd> 
<dt>regex( )</dt> 
<dd><b>regex()</b> is an alias for the <b>regexp()</b> method.</dd> 
<dt>fields( )</dt> 
<dd>This method return the list of all the fields that can be captured. <p>For complex subclasses making a lot of modifications in <b>_preprocess()</b> and <b>_postprocess()</b>, the result may not be accurate.</p> <p>The result of <b>fields()</b> is therefore given for information only.</p> </dd> 
<dt>comments( $bool )</dt> 
<dd>Accessor for the &quot;comments&quot; attribute. <p>Comments are removed by default.</p> </dd> 
<dt>modifiers( $modifiers )</dt> 
<dd>Sets the modifiers that govern how the pattern behaves (for versions of Perl up to 5.9 or so, these are &quot;imsx&quot;). By default no flags are enabled.</dd> 
<dt>anchor_line( $bool )</dt> 
<dd>The resulting pattern will be have the &quot;^&quot; and &quot;$&quot; line boundary assertions at the beginning and end of the pattern, respectively, when the value is true. Set to 0 to disable.</dd> 
<dt>debug( $bool );</dt> 
<dd>Get/set regexp debug mode. <p>If &quot;debug&quot; is set, each time a field (or subfield) is matched, its name (followed by a space) is printed on STDERR. A newline is printed at the beginning of the search. This lets you see where the regexp backtracks, and watch all its attempts to match something. Useful but usually <i>very</i> verbose.</p> <p>This is mainly useful when writing a new Regexp::Log subclass.</p> </dd>
</dl> <h2>SUBCLASSES</h2>
<p>This section explains how to create new subclasses of Regexp::Log.</p> <h3>Package template</h3>
<p>To implement a Regexp::Log::Foo class, you need to create a package that defines the appropriate class variables, as in the following example (this is the complete code for Regexp::Log::Foo!):</p>

<pre>    package Regexp::Log::Foo;
    use base qw( Regexp::Log );
    use vars qw( $VERSION %DEFAULT %FORMAT %REGEXP );
    $VERSION = 0.01;
    # default values
    %DEFAULT = (
        format  =&gt; '%d %c %b',
        capture =&gt; [ 'c' ],
    );
    # predefined format strings
    %FORMAT = ( ':default' =&gt; '%a %b %c', );
    # the regexps that match the various fields
    # this is the difficult part
    %REGEXP = (
        '%a' =&gt; '(?#=a)\d+(?#!a)',
        '%b' =&gt; '(?#=b)th(?:is|at)(?#!b)',
        '%c' =&gt; '(?#=c)(?#=cs)\w+(?#!cs)/(?#=cn)\d+(?#!cn)(?#!c)',
        '%d' =&gt; '(?#=d)(?:foo|bar|baz)(?#!d)',
    );
    # Note that the three hashes (%DEFAULT, %FORMAT and %REGEXP)
    # MUST be defined, even if they are empty.
    # the _regexp field is an internal field used as a template
    # by the regexp()
    # the _preprocess method is used to modify the format string
    # before the fields are expanded to their regexp value
    sub _preprocess {
        my $self = shift;
        # multiple consecutive spaces in the format are compressed
        # to a single space
        $self-&gt;{_regexp} =~ s/ +/ /g;
    }
    # the _postprocess method is used to modify the format string
    # after the fields are expanded to their regexp value
    1;
</pre>
<p>Please note that the <b>_preprocess()</b> and <b>_postprocess()</b> method should only modify the &quot;_regexp&quot; attribute.</p>
<p>The comments are removed after <b>_postprocess()</b> is run, if &quot;comments&quot; is set to a false value.</p> <h3>Some explanations on the regexp format</h3>
<p>You may have noticed the presence of &quot;(?#...)&quot; regexp comments in the previous example. These are used by Regexp::Log to identify the different parts of the log line and compute a regular expression that can capture them.</p>
<p>These comments work just like HTML tags: &quot;(?#=bar)&quot; marks the beginning of a field named <i>bar</i>, and &quot;(?#!bar)&quot; marks the end of the field.</p>
<p>You'll also notice that %c is split in two subfields: &quot;cs&quot; and &quot;cn&quot;, which have their own tags.</p>
<p>Consider the following example script:</p>

<pre>    my $log = Regexp::Log::Foo-&gt;new(
        format =&gt; ':default',
        capture =&gt; [ qw( c cn ) ],
    );
    my $re = $log-&gt;regexp;
    my @fields = $log-&gt;capture();
    while(&lt;&gt;) {
        my @data;
        @data{@fields} = (/$re/g);
        # some more code
    }
</pre>
<p>The %data hash will have two keys: &quot;c&quot; and &quot;cn&quot;, even though &quot;c&quot; already holds the information in &quot;cn&quot;. This gives log mungers a lot of flexibility in what they can get from their log lines, with no added work. Lazyness is a virtue.</p>
<p><b>Important notes:</b></p>
<ul> <li>Since Regexp::Log handles all the capturing parentheses by itself, there must not be any capturing parentheses in any regexp template of a derived class. If there are capturing parentheses in the values of %REGEXP, named captures <i>will not work</i>.</li> <li>All the regexp comments that let the Regexp::Log classes find the named captures must be stored in %REGEXP values. Even if you are using a complex process to create the final regexp (have a look at Regexp::Log::BlueCoat source code), you <i>must</i> put the special regexp comments in %REGEXP.</li>
</ul> <h3>Changing the subclasse default behaviour</h3>
<p>If a subclass that is available from CPAN is buggy or incomplete, or does not exactly fit your log files, it's very easy to add to a Regexp::Log subclass from within your scripts.</p>
<p>Imagine that the %d element of our Regexp::Log::Foo module is incomplete, because it does not match the string &quot;fu&quot; that appears occasionaly (maybe the Regexp::Log::Foo developper didn't know?). Or that you patched the Foo software so that your own version creates non-standard log files.</p>
<p>After emailing the patch to the author, you can temporarily fix your script by adding the following line:</p>

<pre>    $Regexp::Log::Foo::REGEXP{'%d'} = '(?#=d)(?:fu|foo|bar|baz)(?#!d)'
</pre>
<p>That is to say, by replacing the %d entry in the subclass' %REGEXP hash.</p> <h2>BUGS</h2>
<p>Probably. Most of them should be in the derived classes, though.</p>
<p>The <i>t/20debug.t</i> test file fails with Perl 5.6.0 and 5.6.1. I have no idea why, but it may be linked to the use of the &quot;(?{ ... })&quot; regexp construct in the debugging code.</p> <h2>AUTHOR</h2>
<p>Philippe 'BooK' Bruhat &lt;book@cpan.org&gt;.</p> <h2>LICENCE</h2>
<p>This module is free software; you can redistribute it or modify it under the same terms as Perl itself.</p>
