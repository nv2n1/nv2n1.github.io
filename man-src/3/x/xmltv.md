---
title: "xmltv(3)"
name: "xmltv"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmltv/"
description: "XMLTV – Perl extension to read and write TV listings in XMLTV format"
---

<p>XMLTV – Perl extension to read and write TV listings in XMLTV format</p> <h2>SYNOPSIS</h2>
<pre><code>  use XMLTV;
  my $data = XMLTV::parsefile('tv.xml');
  my ($encoding, $credits, $ch, $progs) = @$data;
  my $langs = [ 'en', 'fr' ];
  print 'source of listings is: ', $credits-&gt;{'source-info-name'}, "\n"
      if defined $credits-&gt;{'source-info-name'};
  foreach (values %$ch) {
      my ($text, $lang) = @{XMLTV::best_name($langs, $_-&gt;{'display-name'})};
      print "channel $_-&gt;{id} has name $text\n";
      print "...in language $lang\n" if defined $lang;
  }
  foreach (@$progs) {
      print "programme on channel $_-&gt;{channel} at time $_-&gt;{start}\n";
      next if not defined $_-&gt;{desc};
      foreach (@{$_-&gt;{desc}}) {
          my ($text, $lang) = @$_;
          print "has description $text\n";
          print "...in language $lang\n" if defined $lang;
      }
  }</code></pre><p>The value of $data will be something a bit like:</p><pre><code>  [ 'UTF-8',
    { 'source-info-name' =&gt; 'Ananova', 'generator-info-name' =&gt; 'XMLTV' },
    { 'radio-4.bbc.co.uk' =&gt; { 'display-name' =&gt; [ [ 'en',  'BBC Radio 4' ],
                                                   [ 'en',  'Radio 4'     ],
                                                   [ undef, '4'           ] ],
                               'id' =&gt; 'radio-4.bbc.co.uk' },
      ... },
    [ { start =&gt; '200111121800', title =&gt; [ [ 'Simpsons', 'en' ] ],
        channel =&gt; 'radio-4.bbc.co.uk' },
      ... ] ]</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an interface to read and write files in XMLTV format (a TV listings format defined by xmltv.dtd). In general element names in the XML correspond to hash keys in the Perl data structure. You can think of this module as a bit like <b>XML::Simple</b>, but specialized to the XMLTV file format.</p>
<p>The Perl data structure corresponding to an XMLTV file has four elements. The first gives the character encoding used for text data, typically UTF-8 or ISO-8859-1. (The encoding value could also be undef meaning 'unknown', when the library can't work out what it is.) The second element gives the attributes of the root &lt;tv&gt; element, which give information about the source of the TV listings. The third element is a list of channels, each list element being a hash corresponding to one &lt;channel&gt; element. The fourth element is similarly a list of programmes. More details about the data structure are given later. The easiest way to find out what it looks like is to load some small XMLTV files and use <b>Data::Dumper</b> to print out the resulting structure.</p> <h2>USAGE</h2>
<dl> 
<dt>parse(document)</dt> 
<dd>Takes an XMLTV document (a string) and returns the Perl data structure. It is assumed that the document is valid XMLTV; if not the routine may <b>die()</b> with an error (although the current implementation just warns and continues for most small errors). <p>The first element of the listref returned, the encoding, may vary according to the encoding of the input document, the versions of perl and &quot;XML::Parser&quot; installed, the configuration of the XMLTV library and other factors including, but not limited to, the phase of the moon. With luck it should always be either the encoding of the input file or UTF-8.</p> <p>Attributes and elements in the XML file whose names begin with 'x-' are skipped silently. You can use these to include information which is not currently handled by the XMLTV format, or by this module.</p> </dd> 
<dt>parsefiles(filename...)</dt> 
<dd>Like parse() but takes one or more filenames instead of a string document. The data returned is the merging of those file contents: the programmes will be concatenated in their original order, the channels just put together in arbitrary order (ordering of channels should not matter). <p>It is necessary that each file have the same character encoding, if not, an exception is thrown. Ideally the credits information would also be the same between all the files, since there is no obvious way to merge it - but if the credits information differs from one file to the next, one file is picked arbitrarily to provide credits and a warning is printed. If two files give differing channel definitions for the same XMLTV channel id, then one is picked arbitrarily and a warning is printed.</p> <p>In the simple case, with just one file, you needn't worry about mismatching of encodings, credits or channels.</p> <p>The deprecated function parsefile() is a wrapper allowing just one filename.</p> </dd> 
<dt>parse_callback(document, encoding_callback, credits_callback, channel_callback, programme_callback)</dt> 
<dd>An alternative interface. Whereas parse() reads the whole document and then returns a finished data structure, with this routine you specify a subroutine to be called as each &lt;channel&gt; element is read and another for each &lt;programme&gt; element. <p>The first argument is the document to parse. The remaining arguments are code references, one for each part of the document.</p> <p>The callback for encoding will be called once with a string giving the encoding. In present releases of this module, it is also possible for the value to be undefined meaning 'unknown', but it's hoped that future releases will always be able to figure out the encoding used.</p> <p>The callback for credits will be called once with a hash reference. For channels and programmes, the appropriate function will be called zero or more times depending on how many channels / programmes are found in the file.</p> <p>The four subroutines will be called in order, that is, the encoding and credits will be done before the channel handler is called and all the channels will be dealt with before the first programme handler is called.</p> <p>If any of the code references is undef, nothing is called for that part of the file.</p> <p>For backwards compatibility, if the value for 'encoding callback' is not a code reference but a scalar reference, then the encoding found will be stored in that scalar. Similarly if the 'credits callback' is a scalar reference, the scalar it points to will be set to point to the hash of credits. This style of interface is deprecated: new code should just use four callbacks.</p> <p>For example:</p>  <pre>    my $document = '&lt;tv&gt;...&lt;/tv&gt;';
    my $encoding;
    sub encoding_cb( $ ) { $encoding = shift }
    my $credits;
    sub credits_cb( $ ) { $credits = shift }
    # The callback for each channel populates this hash.
    my %channels;
    sub channel_cb( $ ) {
        my $c = shift;
        $channels{$c-&gt;{id}} = $c;
    }
    # The callback for each programme.  We know that channels are
    # always read before programmes, so the %channels hash will be
    # fully populated.
    #
    sub programme_cb( $ ) {
        my $p = shift;
        print &quot;got programme: $p-&gt;{title}-&gt;[0]-&gt;[0]\n&quot;;
        my $c = $channels{$p-&gt;{channel}};
        print 'channel name is: ', $c-&gt;{'display-name'}-&gt;[0]-&gt;[0], &quot;\n&quot;;
    }
    # Let's go.
    XMLTV::parse_callback($document, \&amp;encoding_cb, \&amp;credits_cb,
                          \&amp;channel_cb, \&amp;programme_cb);
    </pre> </dd> 
<dt>parsefiles_callback(encoding_callback, credits_callback, channel_callback, programme_callback, filenames...)</dt> 
<dd>As parse_callback() but takes one or more filenames to open, merging their contents in the same manner as parsefiles(). Note that the reading is still gradual - you get the channels and programmes one at a time, as they are read. <p>Note that the same &lt;channel&gt; may be present in more than one file, so the channel callback will get called more than once. It's your responsibility to weed out duplicate channel elements (since writing them out again requires that each have a unique id).</p> <p>For compatibility, there is an alias parsefile_callback() which is the same but takes only a single filename, <b>before</b> the callback arguments. This is deprecated.</p> </dd> 
<dt>write_data(data, options...)</dt> 
<dd>Takes a data structure and writes it as XML to standard output. Any extra arguments are passed on to XML::Writer's constructor, for example  <pre>    my $f = new IO::File '&gt;out.xml'; die if not $f;
    write_data($data, OUTPUT =&gt; $f);
    </pre> <p>The encoding used for the output is given by the first element of the data.</p> <p>Normally, there will be a warning for any Perl data which is not understood and cannot be written as XMLTV, such as strange keys in hashes. But as an exception, any hash key beginning with an underscore will be skipped over silently. You can store 'internal use only' data this way.</p> <p>If a programme or channel hash contains a key beginning with 'debug', this key and its value will be written out as a comment inside the &lt;programme&gt; or &lt;channel&gt; element. This lets you include small debugging messages in the XML output.</p> </dd> 
<dt>best_name(languages, pairs [, comparator])</dt> 
<dd>The XMLTV format contains many places where human-readable text is given an optional 'lang' attribute, to allow mixed languages. This is represented in Perl as a pair [ text, lang ], although the second element may be missing or undef if the language is unknown. When several alernatives for an element (such as &lt;title&gt;) can be given, the representation is a list of [ text, lang ] pairs. Given such a list, what is the best text to use? It depends on the user's preferred language. <p>This function takes a list of acceptable languages and a list of [string, language] pairs, and finds the best one to use. This means first finding the appropriate language and then picking the 'best' string in that language.</p> <p>The best is normally defined as the first one found in a usable language, since the XMLTV format puts the most canonical versions first. But you can pass in your own comparison function, for example if you want to choose the shortest piece of text that is in an acceptable language.</p> <p>The acceptable languages should be a reference to a list of language codes looking like 'ru', or like 'de_DE'. The text pairs should be a reference to a list of pairs [ string, language ]. (As a special case if this list is empty or undef, that means no text is present, and the result is undef.) The third argument if present should be a cmp-style function that compares two strings of text and returns 1 if the first argument is better, -1 if the second better, 0 if they're equally good.</p> <p>Returns: [s, l] pair, where s is the best of the strings to use and l is its language. This pair is 'live' - it is one of those from the list passed in. So you can use best_name() to find the best pair from a list and then modify the content of that pair.</p> <p>(This routine depends on the &quot;Lingua::Preferred&quot; module being installed; if that module is missing then the first available language is always chosen.)</p> <p>Example:</p>  <pre>    my $langs = [ 'de', 'fr' ]; # German or French, please
    # Say we found the following under $p-&gt;{title} for a programme $p.
    my $pairs = [ [ 'La CitE des enfants perdus', 'fr' ],
                  [ 'The City of Lost Children', 'en_US' ] ];
    my $best = best_name($langs, $pairs);
    print &quot;chose title $best-&gt;[0]\n&quot;;
    </pre> </dd> 
<dt><b>list_channel_keys()</b>, <b>list_programme_keys()</b></dt> 
<dd>Some users of this module may wish to enquire at runtime about which keys a programme or channel hash can contain. The data in the hash comes from the attributes and subelements of the corresponding element in the XML. The values of attributes are simply stored as strings, while subelements are processed with a handler which may return a complex data structure. These subroutines returns a hash mapping key to handler name and multiplicity. This lets you know what data types can be expected under each key. For keys which come from attributes rather than subelements, the handler is set to 'scalar', just as for subelements which give a simple string. See &quot;DATA STRUCTURE&quot; for details on what the different handler names mean. <p>It is not possible to find out which keys are mandatory and which optional, only a list of all those which might possibly be present. An example use of these routines is the tv_grep program, which creates its allowed command line arguments from the names of programme subelements.</p> </dd> 
<dt>catfiles(w_args, filename...)</dt> 
<dd>Concatenate several listings files, writing the output to somewhere specified by &quot;w_args&quot;. Programmes are catenated together, channels are merged, for credits we just take the first and warn if the others differ. <p>The first argument is a hash reference giving information to pass to &quot;XMLTV::Writer&quot;'s constructor. But do not specify encoding, this will be taken from the input files. catfiles() will abort if the input files have different encodings, unless the 'UTF8'=1 argument is passed in.</p> </dd> 
<dt>cat(data, ...)</dt> 
<dd>Concatenate (and merge) listings data. Programmes are catenated together, channels are merged, for credits we just take the first and warn if the others differ (except that the 'date' of the result is the latest date of all the inputs). <p>Whereas catfiles() reads and writes files, this function takes already-parsed listings data and returns some more listings data. It is much more memory-hungry.</p> </dd> 
<dt>cat_noprogrammes</dt> 
<dd>Like cat() but ignores the programme data and just returns encoding, credits and channels. This is in case for scalability reasons you want to handle programmes individually, but still merge the smaller data.</dd>
</dl> <h2>DATA STRUCTURE</h2>
<p>For completeness, we describe more precisely how channels and programmes are represented in Perl. Each element of the channels list is a hashref corresponding to one &lt;channel&gt; element, and likewise for programmes. The possible keys of a channel (programme) hash are the names of attributes or subelements of &lt;channel&gt; (&lt;programme&gt;).</p>
<p>The values for attributes are not processed in any way; an attribute &quot;fred=&quot;jim&quot;&quot; in the XML will become a hash element with key 'fred', value 'jim'.</p>
<p>But for subelements, there is further processing needed to turn the XML content of a subelement into Perl data. What is done depends on what type of data is stored under that subelement. Also, if a certain element can appear several times then the hash key for that element points to a list of values rather than just one.</p>
<p>The conversion of a subelement's content to and from Perl data is done by a handler. The most common handler is <i>with-lang</i>, used for human-readable text content plus an optional 'lang' attribute. There are other handlers for other data structures in the file format. Often two subelements will share the same handler, since they hold the same type of data. The handlers defined are as follows; note that many of them will silently strip leading and trailing whitespace in element content. Look at the DTD itself for an explanation of the whole file format.</p>
<p>Unless specified otherwise, it is not allowed for an element expected to contain text to have empty content, nor for the text to contain newline characters.</p>
<dl> 
<dt><i>credits</i></dt> 
<dd>Turns a list of credits (for director, actor, writer, etc.) into a hash mapping 'role' to a list of names. The names in each role are kept in the same order. <p>An optional 'guest' attribute for actor with values 'yes' and 'no' is converted to Boolean.</p> </dd> 
<dt><i>scalar</i></dt> 
<dd>Reads and writes a simple string as the content of the XML element.</dd> 
<dt><i>url</i></dt> 
<dd>Reads and writes the &lt;url&gt; element. <p>For backward compatibility it returns a scalar if no 'system' attribute. Otherwise it returns an array of value + 'system' attribute</p> </dd> 
<dt><i>length</i></dt> 
<dd>Converts the content of a &lt;length&gt; element into a number of seconds (so &lt;length units=&quot;minutes&quot;&gt;5&lt;/minutes&gt; would be returned as 300). On writing out again tries to convert a number of seconds to a time in minutes or hours if that would look better.</dd> 
<dt><i>episode-num</i></dt> 
<dd>The representation in Perl of XMLTV's odd episode numbers is as a pair of [ content, system ]. As specified by the DTD, if the system is not given in the file then 'onscreen' is assumed. Whitespace in the 'xmltv_ns' system is unimportant, so on reading it is normalized to a single space on either side of each dot.</dd> 
<dt><i>video</i></dt> 
<dd>The &lt;video&gt; section is converted to a hash. The &lt;present&gt; subelement corresponds to the key 'present' of this hash, 'yes' and 'no' are converted to Booleans. The same applies to &lt;colour&gt;. The content of the &lt;aspect&gt; subelement is stored under the key 'aspect'. These keys can be missing in the hash just as the subelements can be missing in the XML.</dd> 
<dt><i>audio</i></dt> 
<dd>This is similar to <i>video</i>. &lt;present&gt; is a Boolean value, while the content of &lt;stereo&gt; is stored unchanged.</dd> 
<dt><i>previously-shown</i></dt> 
<dd>The 'start' and 'channel' attributes are converted to keys in a hash.</dd> 
<dt><i>presence</i></dt> 
<dd>The content of the element is ignored: it signfies something by its very presence. So the conversion from XML to Perl is a constant true value whenever the element is found; the conversion from Perl to XML is to write out the element if true, don't write anything if false.</dd> 
<dt><i>subtitles</i></dt> 
<dd>The 'type' attribute and the 'language' subelement (both optional) become keys in a hash. But see <i>language</i> for what to pass as the value of that element.</dd> 
<dt><i>rating</i></dt> 
<dd>The rating is represented as a tuple of [ rating, system, icons ]. The last element is itself a listref of structures returned by the <i>icon</i> handler.</dd> 
<dt><i>star-rating</i></dt> 
<dd>In XML this is a string 'X/Y' plus a list of icons. In Perl represented as a pair [ rating, icons ] similar to <i>rating</i>. <p>Multiple star ratings are now supported. For backward compatibility, you may specify a single [rating,icon] or the preferred double array [[rating,system,icon],[rating2,system2,icon2]] (like 'ratings')</p> </dd> 
<dt><i>review</i></dt> 
<dd>In XML this is text with a number of optional attributes. In Perl represented by an array containing [0] #PCDATA [1] hash of attributes.</dd> 
<dt><i>image</i></dt> 
<dd>In XML this is text with a number of optional attributes. In Perl represented by an array containing [0] #PCDATA [1] hash of attributes.</dd> 
<dt><i>icon</i></dt> 
<dd>An icon in XMLTV files is like the &lt;img&gt; element in HTML. It is represented in Perl as a hashref with 'src' and optionally 'width' and 'height' keys.</dd> 
<dt><i>with-lang</i></dt> 
<dd>In XML something like title can be either &lt;title&gt;Foo&lt;/title&gt; or &lt;title lang=&quot;en&quot;&gt;Foo&lt;/title&gt;. In Perl these are stored as [ 'Foo' ] and [ 'Foo', 'en' ]. For the former [ 'Foo', undef ] would also be okay. <p>This handler also has two modifiers which may be added to the name after '/'. <i>/e</i> means that empty text is allowed, and will be returned as the empty tuple [], to mean that the element is present but has no text. When writing with <i>/e</i>, undef will also be understood as present-but-empty. You cannot however specify a language if the text is empty.</p> <p>The modifier <i>/m</i> means that the text is allowed to span multiple lines.</p> <p>So for example <i>with-lang/em</i> is a handler for text with language, where the text may be empty and may contain newlines. Note that the <i>with-lang-or-empty</i> of earlier releases has been replaced by <i>with-lang/e</i>.</p> </dd>
</dl>
<p>Now, which handlers are used for which subelements (keys) of channels and programmes? And what is the multiplicity (should you expect a single value or a list of values)?</p>
<p>The following tables map subelements of &lt;channel&gt; and of &lt;programme&gt; to the handlers used to read and write them. Many elements have their own handler with the same name, and most of the others use <i>with-lang</i>. The third column specifies the multiplicity of the element: <b>*</b> (any number) will give a list of values in Perl, <b>+</b> (one or more) will give a nonempty list, <b>?</b> (maybe one) will give a scalar, and <b>1</b> (exactly one) will give a scalar which is not undef.</p> <h3>Handlers for &lt;channel&gt;</h3>
<dl> 
<dt>display-name, <i>with-lang</i>, <b>+</b></dt> 
 
<dt>icon, <i>icon</i>, <b>*</b></dt> 
 
<dt>url, <i>url</i>, <b>*</b></dt> 

</dl> <h3>Handlers for &lt;programme&gt;</h3>
<dl> 
<dt>title, <i>with-lang</i>, <b>+</b></dt> 
 
<dt>sub-title, <i>with-lang</i>, <b>*</b></dt> 
 
<dt>desc, <i>with-lang/m</i>, <b>*</b></dt> 
 
<dt>credits, <i>credits</i>, <b>?</b></dt> 
 
<dt>date, <i>scalar</i>, <b>?</b></dt> 
 
<dt>category, <i>with-lang</i>, <b>*</b></dt> 
 
<dt>keyword, <i>with-lang</i>, <b>*</b></dt> 
 
<dt>language, <i>with-lang</i>, <b>?</b></dt> 
 
<dt>orig-language, <i>with-lang</i>, <b>?</b></dt> 
 
<dt>length, <i>length</i>, <b>?</b></dt> 
 
<dt>icon, <i>icon</i>, <b>*</b></dt> 
 
<dt>url, <i>url</i>, <b>*</b></dt> 
 
<dt>country, <i>with-lang</i>, <b>*</b></dt> 
 
<dt>episode-num, <i>episode-num</i>, <b>*</b></dt> 
 
<dt>video, <i>video</i>, <b>?</b></dt> 
 
<dt>audio, <i>audio</i>, <b>?</b></dt> 
 
<dt>previously-shown, <i>previously-shown</i>, <b>?</b></dt> 
 
<dt>premiere, <i>with-lang/em</i>, <b>?</b></dt> 
 
<dt>last-chance, <i>with-lang/em</i>, <b>?</b></dt> 
 
<dt>new, <i>presence</i>, <b>?</b></dt> 
 
<dt>subtitles, <i>subtitles</i>, <b>*</b></dt> 
 
<dt>rating, <i>rating</i>, <b>*</b></dt> 
 
<dt>star-rating, <i>star-rating</i>, <b>*</b></dt> 
 
<dt>review, <i>review</i>, <b>*</b></dt> 
 
<dt>image, <i>image</i>, <b>*</b></dt> 

</dl>
<p>At present, no parsing or validation on dates is done because dates may be partially specified in XMLTV. For example '2001' means that the year is known but not the month, day or time of day. Maybe in the future dates will be automatically converted to and from <b>Date::Manip</b> objects. For now they just use the <i>scalar</i> handler. Similar remarks apply to URLs.</p> <h2>WRITING</h2>
<p>When reading a file you have the choice of using parse() to gulp the whole file and return a data structure, or using parse_callback() to get the programmes one at a time, although channels and other data are still read all at once.</p>
<p>There is a similar choice when writing data: the write_data() routine prints a whole XMLTV document at once, but if you want to write an XMLTV document incrementally you can manually create an &quot;XMLTV::Writer&quot; object and call methods on it. Synopsis:</p>

<pre>  use XMLTV;
  my $w = new XMLTV::Writer();
  $w-&gt;comment(&quot;Hello from XML::Writer's comment() method&quot;);
  $w-&gt;start({ 'generator-info-name' =&gt; 'Example code in pod' });
  my %ch = (id =&gt; 'test-channel', 'display-name' =&gt; [ [ 'Test', 'en' ] ]);
  $w-&gt;write_channel(\%ch);
  my %prog = (channel =&gt; 'test-channel', start =&gt; '200203161500',
              title =&gt; [ [ 'News', 'en' ] ]);
  $w-&gt;write_programme(\%prog);
  $w-&gt;end();
</pre>
<p>XMLTV::Writer inherits from XML::Writer, and provides the following extra or overridden methods:</p>
<dl> 
<dt><b>new()</b>, the constructor</dt> 
<dd>Creates an XMLTV::Writer object and starts writing an XMLTV file, printing the DOCTYPE line. Arguments are passed on to XML::Writer's constructor, except for the following: <p>the 'encoding' key if present gives the XML character encoding. For example:</p>  <pre>  my $w = new XMLTV::Writer(encoding =&gt; 'ISO-8859-1');
    </pre> <p>If encoding is not specified, XML::Writer's default is used (currently UTF-8).</p> <p>XMLTW::Writer can also filter out specific days from the data. This is useful if the datasource provides data for periods of time that does not match the days that the user has asked for. The filtering is controlled with the days, offset and cutoff arguments:</p>  <pre>  my $w = new XMLTV::Writer(
      offset =&gt; 1,
      days =&gt; 2,
      cutoff =&gt; &quot;050000&quot; );
    </pre> <p>In this example, XMLTV::Writer will discard all entries that do not have starttimes larger than or equal to 05:00 tomorrow and less than 05:00 two days after tomorrow. The time offset is stripped off the starttime before the comparison is made.</p> </dd> 
<dt><b>start()</b></dt> 
<dd>Write the start of the &lt;tv&gt; element. Parameter is a hashref which gives the attributes of this element.</dd> 
<dt><b>write_channels()</b></dt> 
<dd>Write several channels at once. Parameter is a reference to a hash mapping channel id to channel details. They will be written sorted by id, which is reasonable since the order of channels in an XMLTV file isn't significant.</dd> 
<dt><b>write_channel()</b></dt> 
<dd>Write a single channel. You can call this routine if you want, but most of the time write_channels() is a better interface.</dd> 
<dt><b>write_programme()</b></dt> 
<dd>Write details for a single programme as XML.</dd> 
<dt><b>end()</b></dt> 
<dd>Say you've finished writing programmes. This ends the &lt;tv&gt; element and the file.</dd>
</dl> <h2>AUTHOR</h2>
<p>Ed Avis, ed@membled.com</p> <h2>SEE ALSO</h2>
<p>The file format is defined by the DTD xmltv.dtd, which is included in the xmltv package along with this module. It should be installed in your system's standard place for SGML and XML DTDs.</p>
<p>The xmltv package has a web page at &lt;http://xmltv.org/&gt; which carries information about the file format and the various tools and apps which are distributed with this module.</p>
