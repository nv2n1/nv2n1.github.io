---
title: "DateTime::Format::Builder(3)"
name: "datetime-format-builder"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-format-builder/"
description: "DateTime::Format::Builder – Create DateTime parser classes and objects."
---

<p>DateTime::Format::Builder – Create DateTime parser classes and objects.</p> <h2>VERSION</h2>
<p>version 0.83</p> <h2>SYNOPSIS</h2>
<pre><code>    package DateTime::Format::Brief;
    use DateTime::Format::Builder (
        parsers =&gt; {
            parse_datetime =&gt; [
                {
                    regex  =&gt; qr/^(\d{4})(\d\d)(\d\d)(\d\d)(\d\d)(\d\d)$/,
                    params =&gt; [qw( year month day hour minute second )],
                },
                {
                    regex  =&gt; qr/^(\d{4})(\d\d)(\d\d)$/,
                    params =&gt; [qw( year month day )],
                },
            ],
        }
    );</code></pre><h2>DESCRIPTION</h2>
<p>DateTime::Format::Builder creates DateTime parsers. Many string formats of dates and times are simple and just require a basic regular expression to extract the relevant information. Builder provides a simple way to do this without writing reams of structural code.</p>
<p>Builder provides a number of methods, most of which you'll never need, or at least rarely need. They're provided more for exposing of the module's innards to any subclasses, or for when you need to do something slightly beyond what I expected.</p> <h2>TUTORIAL</h2>
<p>See DateTime::Format::Builder::Tutorial.</p> <h2>ERROR HANDLING AND BAD PARSES</h2>
<p>Often, I will speak of &quot;undef&quot; being returned, however that's not strictly true.</p>
<p>When a simple single specification is given for a method, the method isn't given a single parser directly. It's given a wrapper that will call &quot;on_fail&quot; if the single parser returns &quot;undef&quot;. The single parser must return &quot;undef&quot; so that a multiple parser can work nicely and actual errors can be thrown from any of the callbacks.</p>
<p>Similarly, any multiple parsers will only call &quot;on_fail&quot; right at the end when it's tried all it could.</p>
<p>&quot;on_fail&quot; (see later) is defined, by default, to throw an error.</p>
<p>Multiple parser specifications can also specify &quot;on_fail&quot; with a coderef as an argument in the options block. This will take precedence over the inheritable and overrideable method.</p>
<p>That said, don't throw real errors from callbacks in multiple parser specifications unless you really want parsing to stop right there and not try any other parsers.</p>
<p>In summary: calling a <b>method</b> will result in either a &quot;DateTime&quot; object being returned or an error being thrown (unless you've overridden &quot;on_fail&quot; or &quot;create_method&quot;, or you've specified a &quot;on_fail&quot; key to a multiple parser specification).</p>
<p>Individual <b>parsers</b> (be they multiple parsers or single parsers) will return either the &quot;DateTime&quot; object or &quot;undef&quot;.</p> <h2>SINGLE SPECIFICATIONS</h2>
<p>A single specification is a hash ref of instructions on how to create a parser.</p>
<p>The precise set of keys and values varies according to parser type. There are some common ones though:</p>
<ul> <li>length <p><b>length</b> is an optional parameter that can be used to specify that this particular <i>regex</i> is only applicable to strings of a certain fixed length. This can be used to make parsers more efficient. It's strongly recommended that any parser that can use this parameter does.</p> <p>You may happily specify the same length twice. The parsers will be tried in order of specification.</p> <p>You can also specify multiple lengths by giving it an arrayref of numbers rather than just a single scalar. If doing so, please keep the number of lengths to a minimum.</p> <p>If any specifications without <i>length</i>s are given and the particular <i>length</i> parser fails, then the non-<i>length</i> parsers are tried.</p> <p>This parameter is ignored unless the specification is part of a multiple parser specification.</p> </li> <li>label <p><b>label</b> provides a name for the specification and is passed to some of the callbacks about to mentioned.</p> </li> <li>on_match and on_fail <p><b>on_match</b> and <b>on_fail</b> are callbacks. Both routines will be called with parameters of:</p> </li>
</ul> <ul> <li>input <p><b>input</b> is the input to the parser (after any preprocessing callbacks).</p> </li> <li>label <p><b>label</b> is the label of the parser if there is one.</p> </li> <li>self <p><b>self</b> is the object on which the method has been invoked (which may just be a class name). Naturally, you can then invoke your own methods on it do get information you want.</p> </li> <li><b>args</b> is an arrayref of any passed arguments, if any. If there were no arguments, then this parameter is not given.</li>
</ul> <p>These routines will be called depending on whether the <b>regex</b> match succeeded or failed.</p> <dl> 
<dt>•</dt> 
<dd>preprocess <p><b>preprocess</b> is a callback provided for cleaning up input prior to parsing. It's given a hash as arguments with the following keys:</p> </dd>
</dl> <ul> <li>input <p><b>input</b> is the datetime string the parser was given (if using multiple specifications and an overall <i>preprocess</i> then this is the date after it's been through that preprocessor).</p> </li> <li>parsed <p><b>parsed</b> is the state of parsing so far. Usually empty at this point unless an overall <i>preprocess</i> was given. Items may be placed in it and will be given to any <b>postprocess</b>or and &quot;DateTime-&gt;new&quot; (unless the postprocessor deletes it).</p> </li> <li>self, args, label <p><b>self</b>, <b>args</b>, <b>label</b> as per <i>on_match</i> and <i>on_fail</i>.</p> </li>
</ul> <p>The return value from the routine is what is given to the <i>regex</i>. Note that this is last code stop before the match.</p>
<p><b>Note</b>: mixing <i>length</i> and a <i>preprocess</i> that modifies the length of the input string is probably not what you meant to do. You probably meant to use the <i>multiple parser</i> variant of <i>preprocess</i> which is done <b>before</b> any length calculations. This &quot;single parser&quot; variant of <i>preprocess</i> is performed <b>after</b> any length calculations.</p> <dl> 
<dt>•</dt> 
<dd>postprocess <p><b>postprocess</b> is the last code stop before &quot;DateTime-&gt;new&quot; is called. It's given the same arguments as <i>preprocess</i>. This allows it to modify the parsed parameters after the parse and before the creation of the object. For example, you might use:</p>  <pre>    {
        regex       =&gt; qr/^(\d\d) (\d\d) (\d\d)$/,
        params      =&gt; [qw( year  month  day   )],
        postprocess =&gt; \&amp;_fix_year,
    }
    </pre> <p>where &quot;_fix_year&quot; is defined as:</p>  <pre>    sub _fix_year {
        my %args = @_;
        my ( $date, $p ) = @args{qw( input parsed )};
        $p-&gt;{year} += $p-&gt;{year} &gt; 69 ? 1900 : 2000;
        return 1;
    }
    </pre> <p>This will cause the two digit years to be corrected according to the cut off. If the year was '69' or lower, then it is made into 2069 (or 2045, or whatever the year was parsed as). Otherwise it is assumed to be 19xx. The DateTime::Format::Mail module uses code similar to this (only it allows the cut off to be configured and it doesn't use Builder).</p> <p><b>Note</b>: It is <b>very important</b> to return an explicit value from the <i>postprocess</i> callback. If the return value is false then the parse is taken to have failed. If the return value is true, then the parse is taken to have succeeded and &quot;DateTime-&gt;new&quot; is called.</p> </dd>
</dl>
<p>See the documentation for the individual parsers for their valid keys.</p>
<p>Parsers at the time of writing are:</p>
<ul> <li>DateTime::Format::Builder::Parser::Regex - provides regular expression based parsing.</li> <li>DateTime::Format::Builder::Parser::Strptime - provides strptime based parsing.</li>
</ul> <h3>Subroutines / coderefs as specifications.</h3>
<p>A single parser specification can be a coderef. This was added mostly because it could be and because I knew someone, somewhere, would want to use it.</p>
<p>If the specification is a reference to a piece of code, be it a subroutine, anonymous, or whatever, then it's passed more or less straight through. The code should return &quot;undef&quot; in event of failure (or any false value, but &quot;undef&quot; is strongly preferred), or a true value in the event of success (ideally a &quot;DateTime&quot; object or some object that has the same interface).</p>
<p>This all said, I generally wouldn't recommend using this feature unless you have to.</p> <h3>Callbacks</h3>
<p>I mention a number of callbacks in this document.</p>
<p>Any time you see a callback being mentioned, you can, if you like, substitute an arrayref of coderefs rather than having the straight coderef.</p> <h2>MULTIPLE SPECIFICATIONS</h2>
<p>These are very easily described as an array of single specifications.</p>
<p>Note that if the first element of the array is an arrayref, then you're specifying options.</p>
<ul> <li>preprocess <p><b>preprocess</b> lets you specify a preprocessor that is called before any of the parsers are tried. This lets you do things like strip off timezones or any unnecessary data. The most common use people have for it at present is to get the input date to a particular length so that the <i>length</i> is usable (DateTime::Format::ICal would use it to strip off the variable length timezone).</p> <p>Arguments are as for the <i>single parser</i> <i>preprocess</i> variant with the exception that <i>label</i> is never given.</p> </li> <li>on_fail <p><b>on_fail</b> should be a reference to a subroutine that is called if the parser fails. If this is not provided, the default action is to call &quot;DateTime::Format::Builder::on_fail&quot;, or the &quot;on_fail&quot; method of the subclass of DTFB that was used to create the parser.</p> </li>
</ul> <h2>EXECUTION FLOW</h2>
<p>Builder allows you to plug in a fair few callbacks, which can make following how a parse failed (or succeeded unexpectedly) somewhat tricky.</p> <h3>For Single Specifications</h3>
<p>A single specification will do the following:</p>
<p>User calls parser:</p>

<pre>    my $dt = $class-&gt;parse_datetime($string);
</pre>
<dl> 
<dt>1.</dt> 
<dd><i>preprocess</i> is called. It's given $string and a reference to the parsing workspace hash, which we'll call $p. At this point, $p is empty. The return value is used as $date for the rest of this single parser. Anything put in $p is also used for the rest of this single parser.</dd> 
<dt>2.</dt> 
<dd><i>regex</i> is applied.</dd> 
<dt>3.</dt> 
<dd>If <i>regex</i> <b>did not</b> match, then <i>on_fail</i> is called (and is given $date and also <i>label</i> if it was defined). Any return value is ignored and the next thing is for the single parser to return &quot;undef&quot;. <p>If <i>regex</i> <b>did</b> match, then <i>on_match</i> is called with the same arguments as would be given to <i>on_fail</i>. The return value is similarly ignored, but we then move to step 4 rather than exiting the parser.</p> </dd> 
<dt>4.</dt> 
<dd><i>postprocess</i> is called with $date and a filled out $p. The return value is taken as a indication of whether the parse was a success or not. If it wasn't a success then the single parser will exit at this point, returning undef.</dd> 
<dt>5.</dt> 
<dd>&quot;DateTime-&gt;new&quot; is called and the user is given the resultant &quot;DateTime&quot; object.</dd>
</dl>
<p>See the section on error handling regarding the &quot;undef&quot;s mentioned above.</p> <h3>For Multiple Specifications</h3>
<p>With multiple specifications:</p>
<p>User calls parser:</p>

<pre>    my $dt = $class-&gt;complex_parse($string);
</pre>
<dl> 
<dt>1.</dt> 
<dd>The overall <i>preprocess</i>or is called and is given $string and the hashref $p (identically to the per parser <i>preprocess</i> mentioned in the previous flow). <p>If the callback modifies $p then a <b>copy</b> of $p is given to each of the individual parsers. This is so parsers won't accidentally pollute each other's workspace.</p> </dd> 
<dt>2.</dt> 
<dd>If an appropriate length specific parser is found, then it is called and the single parser flow (see the previous section) is followed, and the parser is given a copy of $p and the return value of the overall <i>preprocess</i>or as $date. <p>If a &quot;DateTime&quot; object was returned so we go straight back to the user.</p> <p>If no appropriate parser was found, or the parser returned &quot;undef&quot;, then we progress to step 3!</p> </dd> 
<dt>3.</dt> 
<dd>Any non-<i>length</i> based parsers are tried in the order they were specified. <p>For each of those the single specification flow above is performed, and is given a copy of the output from the overall preprocessor.</p> <p>If a real &quot;DateTime&quot; object is returned then we exit back to the user.</p> <p>If no parser could parse, then an error is thrown.</p> </dd>
</dl>
<p>See the section on error handling regarding the &quot;undef&quot;s mentioned above.</p> <h2>METHODS</h2>
<p>In the general course of things you won't need any of the methods. Life often throws unexpected things at us so the methods are all available for use.</p> <h3>import</h3>
<p>&quot;import&quot; is a wrapper for &quot;create_class&quot;. If you specify the <i>class</i> option (see documentation for &quot;create_class&quot;) it will be ignored.</p> <h3>create_class</h3>
<p>This method can be used as the runtime equivalent of &quot;import&quot;. That is, it takes the exact same parameters as when one does:</p>

<pre>    use DateTime::Format::Builder ( ... )
</pre>
<p>That can be (almost) equivalently written as:</p>

<pre>    use DateTime::Format::Builder;
    DateTime::Format::Builder-&gt;create_class( ... );
</pre>
<p>The difference being that the first is done at compile time while the second is done at run time.</p>
<p>In the tutorial I said there were only two parameters at present. I lied. There are actually three of them.</p>
<ul> <li>parsers <p><b>parsers</b> takes a hashref of methods and their parser specifications. See the DateTime::Format::Builder::Tutorial for details.</p> <p>Note that if you define a subroutine of the same name as one of the methods you define here, an error will be thrown.</p> </li> <li>constructor <p><b>constructor</b> determines whether and how to create a &quot;new&quot; function in the new class. If given a true value, a constructor is created. If given a false value, one isn't.</p> <p>If given an anonymous sub or a reference to a sub then that is used as &quot;new&quot;.</p> <p>The default is 1 (that is, create a constructor using our default code which simply creates a hashref and blesses it).</p> <p>If your class defines its own &quot;new&quot; method it will not be overwritten. If you define your own &quot;new&quot; and <b>also</b> tell Builder to define one an error will be thrown.</p> </li> <li>verbose <p><b>verbose</b> takes a value. If the value is &quot;undef&quot;, then logging is disabled. If the value is a filehandle then that's where logging will go. If it's a true value, then output will go to &quot;STDERR&quot;.</p> <p>Alternatively, call $DateTime::Format::Builder::verbose with the relevant value. Whichever value is given more recently is adhered to.</p> <p>Be aware that verbosity is a global setting.</p> </li> <li>class <p><b>class</b> is optional and specifies the name of the class in which to create the specified methods.</p> <p>If using this method in the guise of &quot;import&quot; then this field will cause an error so it is only of use when calling as &quot;create_class&quot;.</p> </li> <li>version <p><b>version</b> is also optional and specifies the value to give $VERSION in the class. It's generally not recommended unless you're combining with the <i>class</i> option. A &quot;ExtUtils::MakeMaker&quot; / &quot;CPAN&quot; compliant version specification is much better.</p> </li>
</ul>
<p>In addition to creating any of the methods it also creates a &quot;new&quot; method that can instantiate (or clone) objects.</p> <h2>SUBCLASSING</h2>
<p>In the rest of the documentation I've often lied in order to get some of the ideas across more easily. The thing is, this module's very flexible. You can get markedly different behaviour from simply subclassing it and overriding some methods.</p> <h3>create_method</h3>
<p>Given a parser coderef, returns a coderef that is suitable to be a method.</p>
<p>The default action is to call &quot;on_fail&quot; in the event of a non-parse, but you can make it do whatever you want.</p> <h3>on_fail</h3>
<p>This is called in the event of a non-parse (unless you've overridden &quot;create_method&quot; to do something else.</p>
<p>The single argument is the input string. The default action is to call &quot;croak&quot;. Above, where I've said parsers or methods throw errors, this is the method that is doing the error throwing.</p>
<p>You could conceivably override this method to, say, return &quot;undef&quot;.</p> <h2>USING BUILDER OBJECTS aka USERS USING BUILDER</h2>
<p>The methods listed in the METHODS section are all you generally need when creating your own class. Sometimes you may not want a full blown class to parse something just for this one program. Some methods are provided to make that task easier.</p> <h3>new</h3>
<p>The basic constructor. It takes no arguments, merely returns a new &quot;DateTime::Format::Builder&quot; object.</p>

<pre>    my $parser = DateTime::Format::Builder-&gt;new;
</pre>
<p>If called as a method on an object (rather than as a class method), then it clones the object.</p>

<pre>    my $clone = $parser-&gt;new;
</pre> <h3>clone</h3>
<p>Provided for those who prefer an explicit &quot;clone&quot; method rather than using &quot;new&quot; as an object method.</p>

<pre>    my $clone_of_clone = $clone-&gt;clone;
</pre> <h3>parser</h3>
<p>Given either a single or multiple parser specification, sets the object to have a parser based on that specification.</p>

<pre>    $parser-&gt;parser(
        regex  =&gt; qr/^ (\d{4}) (\d\d) (\d\d) $/x;
        params =&gt; [qw( year    month  day    )],
    );
</pre>
<p>The arguments given to &quot;parser&quot; are handed directly to &quot;create_parser&quot;. The resultant parser is passed to &quot;set_parser&quot;.</p>
<p>If called as an object method, it returns the object.</p>
<p>If called as a class method, it creates a new object, sets its parser and returns that object.</p> <h3>set_parser</h3>
<p>Sets the parser of the object to the given parser.</p>

<pre>    $parser-&gt;set_parser($coderef);
</pre>
<p>Note: this method does not take specifications. It also does not take anything except coderefs. Luckily, coderefs are what most of the other methods produce.</p>
<p>The method return value is the object itself.</p> <h3>get_parser</h3>
<p>Returns the parser the object is using.</p>

<pre>    my $code = $parser-&gt;get_parser;
</pre> <h3>parse_datetime</h3>
<p>Given a string, it calls the parser and returns the &quot;DateTime&quot; object that results.</p>

<pre>    my $dt = $parser-&gt;parse_datetime('1979 07 16');
</pre>
<p>The return value, if not a &quot;DateTime&quot; object, is whatever the parser wants to return. Generally this means that if the parse failed an error will be thrown.</p> <h3>format_datetime</h3>
<p>If you call this function, it will throw an error.</p> <h2>LONGER EXAMPLES</h2>
<p>Some longer examples are provided in the distribution. These implement some of the common parsing DateTime modules using Builder. Each of them are, or were, drop in replacements for the modules at the time of writing them.</p> <h2>THANKS</h2>
<p>Dave Rolsky (DROLSKY) for kickstarting the DateTime project, writing DateTime::Format::ICal and DateTime::Format::MySQL, and some much needed review.</p>
<p>Joshua Hoblitt (JHOBLITT) for the concept, some of the API, impetus for writing the multi-length code (both one length with multiple parsers and single parser with multiple lengths), blame for the Regex custom constructor code, spotting a bug in Dispatch, and more much needed review.</p>
<p>Kellan Elliott-McCrea (KELLAN) for even more review, suggestions, DateTime::Format::W3CDTF and the encouragement to rewrite these docs almost 100%!</p>
<p>Claus Färber (CFAERBER) for having me get around to fixing the auto-constructor writing, providing the 'args'/'self' patch, and suggesting the multi-callbacks.</p>
<p>Rick Measham (RICKM) for DateTime::Format::Strptime which Builder now supports.</p>
<p>Matthew McGillis for pointing out that &quot;on_fail&quot; overriding should be simpler.</p>
<p>Simon Cozens (SIMON) for saying it was cool.</p> <h2>SEE ALSO</h2>
<p>&quot;datetime@perl.org&quot; mailing list.</p>
<p>http://datetime.perl.org/</p>
<p>perl, DateTime, DateTime::Format::Builder::Tutorial, DateTime::Format::Builder::Parser</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/DateTime-Format-Builder/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for DateTime-Format-Builder can be found at &lt;https://github.com/houseabsolute/DateTime-Format-Builder&gt;.</p> <h2>DONATIONS</h2>
<p>If you'd like to thank me for the work I've done on this module, please consider making a &quot;donation&quot; to me via PayPal. I spend a lot of free time creating free software, and would appreciate any support you'd care to offer.</p>
<p>Please note that <b>I am not suggesting that you must do this</b> in order for me to continue working on this particular software. I will continue to do so, inasmuch as I have in the past, for as long as it interests me.</p>
<p>Similarly, a donation made in this way will probably not make me work on this software much more, unless I get so many donations that I can consider working on free software full time (let's all have a chuckle at that together).</p>
<p>To donate, log into PayPal and send money to autarch@urth.org, or use the button at &lt;https://www.urth.org/fs-donation.html&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Iain Truskett &lt;spoon@cpan.org&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Daisuke Maki &lt;daisuke@endeworks.jp&gt;</li> <li>James Raspass &lt;jraspass@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
