---

title: "tv_grep(1)"
name: "tv_grep"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tv_grep/"
description: "tv_grep – Filter programmes and channels from an XMLTV listings file."
---

<p>tv_grep – Filter programmes and channels from an XMLTV listings file.</p> <h2>SYNOPSIS</h2>
<pre><code>"tv_grep [--help] [--output FILE] [--ignore-case|-i] (EXPR | REGEXP) [FILE...]"</code></pre><h2>DESCRIPTION</h2>
<p>Reads XMLTV listings data and writes out data containing some of the programmes and channels from the original. Which programmes and channels are left in the output is controlled by the regexp or Boolean expression given.</p>
<p>Simple usage is <b>tv_grep REGEXP [FILE...]</b>, where <b>REGEXP</b> is a Perl 5 regular expression (see <b><a href="/docs/linux/man/1-perlre/">perlre</a></b>(1)). This finds all &lt;programme&gt; elements containing text matching the regexp. The channels are left unchanged, that is, all the &lt;channel&gt; elements are output.</p>
<p>For more advanced searches, you can specify a Boolean expression (which loosely follows the style of <b><a href="/docs/linux/man/1-find/">find</a></b>(1)). There are many tests for matching programme content against a regular expression, a few for matching channels and programmes on those channels, and a few special tests.</p> <h2>OPTIONS</h2>
<p><b>--output FILE</b> write to FILE rather than standard output.</p>
<p><b>--ignore-case</b>, <b>-i</b> treat all regular expression matches as case insensitive.</p> <h2>EXPRESSIONS</h2> <h3>PROGRAMME CONTENT TESTS</h3>
<p>The tests for programme content match against particular attributes or subelements of the &lt;programme&gt; element in the XML data. Each test is named the same as the attribute or element it matches. Those which take a regexp as an argument match if the programme contains at least one attribute or element of the same name whose content matches the regexp. Those which do not take a regexp match if the programme simply contains one or more attributes or elements of that name.</p>
<p>Some elements may or may not have content - they may just be empty. The regular expression '' (the empty string) matches any element, even one with empty content, while a nonempty regular expression matches only those with content.</p>
<p>For example, <b>--desc Racing</b> matches a programme if the programme has at least one &lt;desc&gt; element whose content contains 'Racing'. <b>--stop ''</b> (the second argument is the empty string) matches a programme if the programme gives a stop time.</p>
<p>There are some elements where only yes/no matching is possible, where you cannot give a regexp to query the element's content. For these the second <b>''</b> argument is mandatory. For example <b>--previously-shown ''</b> will match programmes which have that element, but a test of <b>--previously-shown foo</b> will give an error because querying the content of previously-shown is not implemented. The additional empty-string argument is to leave room for future expansion.</p>
<p>The content tests are generated from the XMLTV file format. The current set of programme content tests is:</p>
<p><b>--audio</b> ''</p>
<p><b>--category</b> REGEXP</p>
<p><b>--channel</b> REGEXP</p>
<p><b>--clumpidx</b> REGEXP</p>
<p><b>--country</b> REGEXP</p>
<p><b>--credits</b> ''</p>
<p><b>--date</b> REGEXP</p>
<p><b>--desc</b> REGEXP</p>
<p><b>--episode-num</b> ''</p>
<p><b>--icon</b> ''</p>
<p><b>--image</b> ''</p>
<p><b>--keyword</b> REGEXP</p>
<p><b>--language</b> REGEXP</p>
<p><b>--last-chance</b> REGEXP</p>
<p><b>--length</b> ''</p>
<p><b>--new</b></p>
<p><b>--orig-language</b> REGEXP</p>
<p><b>--pdc-start</b> REGEXP</p>
<p><b>--premiere</b> REGEXP</p>
<p><b>--previously-shown</b> ''</p>
<p><b>--rating</b> ''</p>
<p><b>--review</b> ''</p>
<p><b>--showview</b> REGEXP</p>
<p><b>--star-rating</b> ''</p>
<p><b>--start</b> REGEXP</p>
<p><b>--stop</b> REGEXP</p>
<p><b>--sub-title</b> REGEXP</p>
<p><b>--subtitles</b> ''</p>
<p><b>--title</b> REGEXP</p>
<p><b>--url</b> ''</p>
<p><b>--video</b> ''</p>
<p><b>--videoplus</b> REGEXP</p>
<p><b>--vps-start</b> REGEXP</p>
<p>While every attribute and subelement of &lt;programme&gt; elements is included in the above list, for some of them it is normally more convenient to use the special tests described below.</p> <h3>CHANNEL TESTS</h3>
<p>There are three tests for channels. These filter both &lt;programme&gt; and &lt;channel&gt; elements: if a channel is filtered out then all programmes on that channel are too.</p>
<p><b>--channel-name REGEXP</b> True if the channel has a &lt;name&gt; whose content matches REGEXP.</p>
<p><b>--channel-id CHANNEL_ID</b> True if the channel's XMLTV id is exactly equal to CHANNEL_ID.</p>
<p><b>--channel-id-exp REGEXP</b> True if the channel has a &lt;id&gt; whose content matches REGEXP.</p> <h3>TIME TESTS</h3>
<p>Normally you don't want to test time strings with a regular expression but rather compare them with some other time. There are two tests for this.</p>
<p><b>--on-after DATE</b> True if the programme will be broadcast at or after DATE, or will be part of the way through broadcasting at DATE. (Note: a programme is considered to be broadcasting from its start time, up to but not including its stop time.) DATE can be given in any sane date format; but if you don't specify the timezone then UTC is assumed. To remove all the programmes you have already missed, try <b>--on-after now</b>.</p>
<p><b>--on-before DATE</b> True if the programme will be broadcast wholly before DATE, or if it will be part of the way through broadcasting at DATE. To remove all the programmes that haven't yet begun broadcasting, try <b>--on-before now</b>. You can use <b>--on-before</b> and <b>--on-after</b> together to find all programmes which are broadcasting at a certain time.</p>
<p>Another way of thinking about these two tests is that <b>--on-after</b> <b>now</b> gives 'all programmes you could possibly still watch, although perhaps only catching the end'. <b>--on-before now</b> gives 'all programmes you could possibly have seen, even if only the start'.</p>
<p><b>--eval CODE</b> Evaluate CODE as Perl code, use the return value to decide whether to keep the programme. The Perl code will be given the programme data in $_ in XMLTV.pm hash format (see XMLTV). The code can actually modify the programme passed in, which can be used for quick fixups. This option is not intended for normal use, but as an escape in case none of the existing tests is what you want. If you develop any useful bits of code, please submit them to be included as new tests.</p> <h3>LOGICAL OPERATORS</h3>
<p><b>EXPR1 --and EXPR2</b>, <b>EXPR1 -and EXPR2</b>, <b>EXPR1 EXPR2</b></p>
<p><b>EXPR1 --or EXPR2</b>, <b>EXPR1 -or EXPR2</b></p>
<p><b>--not EXPR</b>, <b>-not EXPR</b>, <b>! EXPR</b></p>
<p>Of these, 'not' binds tightest, affecting the following predicate only. 'and' is next, and 'or' binds loosest.</p> <h2>SEE ALSO</h2>
<p><b>xmltv</b>(5), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/3-xmltv/">XMLTV</a></b>(3).</p> <h2>AUTHOR</h2>
<p>Ed Avis, ed@membled.com</p> <h2>BUGS</h2>
<p>The --on-after test cannot be totally accurate when the input data did not give a stop time for a programme. In this case we assume the stop time is equal to the start time. This filters out more programmes than if the stop time were given. There will be a warning if this happens more than once on any single channel. It could be worthwhile to filter the listings data through <b><a href="/docs/linux/man/1-tv_sort/">tv_sort</a></b>(1) beforehand to add stop times.</p>
<p>Similar remarks apply to --on-before: if the stop time is missing we assume it is equal to the start time, and this can mean leaving in a programme which, if it had a stop time, would be removed.</p>
<p>The assumption of UTC for dates without timezones could be considered a bug. Perhaps the user input should be interpreted according to the local timezone. OTOH, if the data has no timezones and neither does the user input, then things will work as expected.</p>
<p>The simple usage is the only way to match against all a programme's content because some things (like &lt;credits&gt;) do not have programme content tests defined. It actually works by stringifying the whole programme and regexp matching that, which means that it could give wrong results for regular expressions containing quote characters or some punctuation symbols. This is not particularly likely to happen in practice.</p>
<p>Some listings sources generate timeslots containing two or more programmes in succession. This is represented in XMLTV with the 'clumpidx' attribute. If tv_grep selects only some of the programmes from a clump, then it will alter the clumpidx of those remaining to make it consistent. This is maybe not ideal, perhaps the clumpidx should be left unchanged so it's obvious that something is missing, but at least it prevents complaints from other XMLTV tools about badly formed clumps. The clumpidx handling does mean that tv_grep is not always idempotent.</p>
