---
title: "lookup(1)"
name: "lookup"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lookup/"
description: "lookup – interactive file search and display"
---

<p><br/>
April 22nd, 1994</p> <h2>NAME</h2>
<p>lookup - interactive file search and display</p> <h2>SYNOPSIS</h2>
<pre><code>lookup [ args ] [ file ... ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Lookup</i> allows the quick interactive search of text files. It supports ASCII, JIS-ROMAN, and Japanese EUC Packed formated text, and has an integrated romaji→kana converter.</p> <h2>THIS MANUAL</h2>
<p><i>Lookup</i> is flexible for a variety of applications. This manual will, however, focus on the application of searching Jim Breen's <i>edict</i> (Japanese-English dictionary) and <i>kanjidic</i> (kanji database). Being familiar with the content and format of these files would be helpful. See the INFO section near the end of this manual for information on how to obtain these files and their documentation.</p> <h2>OVERVIEW OF MAJOR FEATURES</h2>
<p>The following just mentions some major features to whet your appetite to actually read the whole manual (-:</p>
<dl> 
<dt>Romaji-to-Kana Converter</dt> 
<dd><i>Lookup</i> can convert romaji to kana for you, even“on the fly”as you type.</dd> 
<dt>Fuzzy Searching</dt> 
<dd>Searches can be a bit“vague”or“fuzzy”, so that you'll be able to find“東京”even if you try to search for“ときょ”(the proper yomikata being“とうきょう”). </dd> 
<dt>Regular Expressions</dt> 
<dd>Uses the powerful and expressive <i>regular expression</i> for searching. One can easily specify complex searches that affect“I want lines that look like such-and-such, but not like this-and-that, but that also have this particular characteristic....”</dd> 
<dt>Wildcard ``Glob'' Patterns</dt> 
<dd>Optionally, can use well-known filename wildcard patterns instead of full-fledged regular expressions.</dd> 
<dt>Filters</dt> 
<dd>You can have <i>lookup</i> not list certain lines that would otherwise match your search, yet can optionally save them for quick review. For example, you could have all name-only entries from <i>edict</i> filtered from normal output.</dd> 
<dt>Automatic Modifications</dt> 
<dd>Similarly, you can do a standard search-and-replace on lines just before they print, perhaps to remove information you don't care to see on most searches. For example, if you're generally not interested in <i>kanjidic</i>'s info on Chinese readings, you can have them removed from lines before printing.</dd> 
<dt>Smart Word-Preference Mode</dt> 
<dd>You can have <i>lookup</i> list only entries with <i>whole words</i> that match your search (as opposed to an <i>embedded</i> match, such as finding“the”inside“them”), but if no whole-word matches exist, will go ahead and list any entry that matches the search.</dd> 
<dt>Handy Features</dt> 
<dd>Other handy features include a dynamically settable and parameterized prompt, automatic highlighting of that part of the line that matches your search, an output pager, readline-like input with horizontal scrolling for long input lines, a“.lookup”startup file, automated programability, and much more. Read on!</dd>
</dl> <h2>REGULAR EXPRESSIONS</h2>
<p><i>Lookup</i> makes liberal use of <i>regular expressions</i> (or <i>regex</i> for short) in controlling various aspects of the searches. If you are not familiar with the important concepts of regexes, read the tutorial appendix of this manual before continuing.</p> <h2>JAPANESE CHARACTER ENCODING METHODS</h2>
<p>Internally, <i>lookup</i> works with Japanese packed-format EUC, and all files loaded must be encoded similarly. If you have files encoded in JIS or Shift-JIS, you must first convert them to EUC before loading (see the INFO section for programs that can do this).</p>
<p>Interactive input and output encoding, however, may be be selected via the -jis, -sjis, and -euc invocation flags (default is -euc), or by various commands to the program (described later).</p>
<p>Make sure to use the encoding appropriate for your system. If you're using kterm under the X Window System, you can use <i>lookup</i>'s -jis flag to match kterm's default JIS encoding. Or, you might use kterm's“-km euc”startup option (or menu selection) to put kterm into EUC mode. Also, I have found kterm's scrollbar (“-sb -sl 500”) to be quite useful.</p>
<p>With many“English”fonts in Japan, the character that normally prints as a backslash (halfwidth version of ＼) in The States appears as a yen symbol (the half-width version of ￥). How it will appear on your system is a function of what font you use and what output encoding method you choose, which may be different from the font and method that was used to print this manual (both of which may be different from what's printed on your keyboard's appropriate key). Make sure to keep this in mind while reading.</p>
 <h2>STARTUP</h2>
<p>Let's assume that your copy of <i>edict</i> is in ~/lib/edict. You can start the program simply with</p>
<pre>        lookup ~/lib/edict
</pre>
<p>You'll note that <i>lookup</i> spends some time building an index before the default“lookup&gt; ”prompt appears.</p>
<p><i>Lookup</i> gains much of its search speed by constructing an index of the file(s) to be searched. Since building the index can be time consuming itself, you can have <i>lookup</i> write the built index to a file that can be quickly loaded the next time you run the program. Index files will be given a“.jin”(Jeffrey's Index) ending.</p>
<p>Let's build the indices for <i>edict</i> and <i>kanjidic</i> now:</p>
<pre>        lookup -write ~/lib/edict ~/lib/kanjidic
</pre><p>This will create the index files</p><pre>       ~/lib/edict.jin
       ~/lib/kanjidic.jin</pre><p>and exit.</p><p>You can now re-start <i>lookup ,</i> automatically using the pre-computed index files as:</p>
<pre>       lookup ~/lib/edict ~/lib/kanjidic
</pre><p>You should then be presented with the prompt without having to wait for the index to be constructed (but see the section on Operating System concerns for possible reasons of delay).</p><h2>INPUT</h2>
<p>There are basically two types of input: searches and commands. Commands do such things as tell <i>lookup</i> to load more files or set flags. Searches report lines of a file that match some search specifier (where lines to search for are specified by one or more regular expressions).</p>
<p>The input syntax may perhaps at first seem odd, but has been designed to be powerful and concise. A bit of time invested to learn it well will pay off greatly when you need it.</p> <h2>BRIEF EXAMPLE</h2>
<p>Assuming you've started <i>lookup</i> with <i>edict</i> and <i>kanjidic</i> as noted above, let's try a few searches. In these examples, the</p>
<pre>    “search [edict]&gt; ”</pre>
<p>is the prompt. Note that the space after the‘&gt;’is part of the prompt.</p>
<p>Given the input:</p>
<pre>  search [edict]&gt; tranquil
</pre><p><i>lookup</i> will report all lines with the string“tranquil”in them. There are currently about a dozen such lines, two of which look like:</p><pre>  安らか [やすらか] /peaceful (an)/tranquil/calm/restful/
  安らぎ [やすらぎ] /peace/tranquility/
</pre>
<p>Notice that lines with“tranquil”<i>and</i>“tranquility”matched? This is because“tranquil”was embedded in the word“tranquility”. You could restrict the search to only the <i>word</i>“tranquil”by prepending the special“start of word”symbol‘&lt;’and appending the special“end of word”symbol‘&gt;’to the regex, as in:</p>
<pre>  search [edict]&gt; &lt;tranquil&gt;
</pre>
<p>This is the regular expression that says“the beginning of a word, followed by a‘t’,‘r’, ...,‘l’, which is at the end of a word.”The current version of <i>edict</i> has just three matching entries.</p>
<p>Let's try another:</p>
<pre>  search [edict]&gt; fukushima
</pre><p>This is a search for the“English”fukushima -- ways to search for kana or kanji will be explored later. Note that among the several lines selected and printed are:</p><pre>  副島 [ふくしま] /Fukushima (pn,pl)/
  木曽福島 [きそふくしま] /Kisofukushima (pl)/
</pre>
<p>By default, searches are done in a case-insensitive manner --‘F’and‘f’are treated the same by <i>lookup</i>, at least so far as the matching goes. This is called <i>case folding</i>.</p>
<p>Let's give a command to turn this option off, so that‘f’and‘F’won't be considered the same. Here's an odd point about <i>lookup's</i> input syntax: the default setting is that all command lines must begin with a space. The space is the (default) command-introduction character and tells the input parser to expect a command rather than a search regular expression. <i>It is a common mistake at first to forget the leading space when</i> issuing a command. Be careful.</p>
<p>Try the command“ fold”to report the current status of case-folding. Notice that as soon as you type the space, the prompt changes to</p>
<pre>  “lookup command&gt; ”</pre><p>as a reminder that now you're typing a command rather than a search specification.</p>
<pre>  lookup command&gt;  fold
</pre><p>The reply should be“file #0's case folding is on”</p><p>You can actually turn it off with“ fold off”. Now try the search for“fukushima”again. Notice that this time the entries with“Fukushima”aren't listed? Now try the search string“Fukushima”and see that the entries with“fukushima”aren't listed.</p>
<p>Case folding is usually very convenient (it also makes corresponding katakana and hiragana match the same), so don't forget to turn it back on:</p>
<pre>  lookup command&gt;  fold on
</pre> <h2>JAPANESE INPUT</h2>
<p><i>Lookup</i> has an automatic romaji→kana converter. A leading‘/’indicates that romaji is to follow. Try typing“/tokyo”and you'll see it convert to“/ときょ”as you type. When you hit return, <i>lookup</i> will list all lines that have a“ときょ”somewhere in them. Well, sort of. Look carefully at the lines which match. Among them (if you had case folding back on) you'll see:</p>
<pre>  キリスト教 [キリストきょう] /Christianity/
  東京 [とうきょう] /Toukyou (pl)/Tokyo/current capital of Japan/
  凸鏡 [とっきょう] /convex lens/
</pre>
<p>The first one has“ときょ”in it (as“トきょ”, where the katakana“ト”matches in a case-insensitive manner to the hiragana“と”), but you might consider the others unexpected, since they don't have“ときょ”in them. They're close (“とうきょ”and“とっきょ”), but not exact. This is the result of <i>lookup</i>'s“fuzzification”. Try the command“ fuzz”(again, don't forget the command-introduction space). You'll see that fuzzification is turned on. Turn it off with“ fuzz off”and try“/tokyo”(which will convert as you type) again. This time you only get the lines which have“ときょ”exactly (well, case folding is still on, so it might match katakana as well).</p>
<p>In a fuzzy search, length of vowels is ignored --“と”is considered the same as“とう”, for example. Also, the presence or absence of any“っ”character is ignored, and the pairs じ ぢ, ず づ, え ゑ, and お を are considered identical in a fuzzy search.</p>
<p>It might be convenient to consider a fuzzy search to be a“pronunciation search”. Special note: fuzzification will not be performed if a regular expression“*”,“+”,or“?”modifies a non-ASCII character. This is not an issue when input patterns are filename-like wildcard patterns (discussed below).</p>
<p>In addition to kana fuzziness, there's one special case for kanji when fuzziness is on. The kanji repeater mark“々”will be recognized such that“時々”and“時時”will match each-other.</p>

<p>Turn fuzzification back on (“fuzz on”), and search for all <i>whole words</i> which sound like“tokyo”. That search would be specified as:</p>
<pre>  search [edict]&gt; /&lt;tokyo&gt;
</pre><p>(again, the“tokyo”will be converted to“ときょ”as you type). My copy of <i>edict</i> has the three lines</p><pre>  東京 [とうきょう] /Toukyou (pl)/Tokyo/current capital of Japan/
  特許 [とっきょ] /special permission/patent/
  凸鏡 [とっきょう] /convex lens/
</pre><p>This kind of whole-word romaji-to-kana search is so common, there's a special short cut. Instead of typing“/&lt;tokyo&gt;”, you can type“[tokyo]”. The leading‘[’means“start romaji”<i>and</i>“start of word”. Were you to type“&lt;tokyo&gt;”instead (without a leading‘/’or‘[’to indicate romaji-to-kana conversion), you would get all lines with the <i>English</i> whole-word“tokyo”in them. That would be a reasonable request as well, but not what we want at the moment.</p><p>Besides the kana conversion, you can use any cut-and-paste that your windowing system might provide to get Japanese text onto the search line. Cut“ときょ”from somewhere and paste onto the search line. When hitting enter to run the search, you'll notice that it is done without fuzzification (even if the fuzzification flag was“on”). That's because there's no leading‘/’. Not only does a leading‘/’ndicate that you want the romaji-to-kana conversion, but that you want it done fuzzily.</p>
<p>So, if you'd like fuzzy cut-and-paste, just type a leading‘/’efore pasting (or go back and prepend one after pasting).</p>
<p>These examples have all been pretty simple, but you can use all the power that regexes have to offer. As a slightly more complex example, the search“&lt;gr[ea]y&gt;”would look for all lines with the words“grey”or“gray”in them. Since the‘[’isn't the first character of the line, it doesn't mean what was mentioned above (start-of-word romaji). In this case, it's just the regular-expression“class”indicator.</p>
<p>If you feel more comfortable using filename-like“*.txt”wildcard patterns, you can use the“wildcard on”command to have patterns be considered this way.</p>
<p>This has been a quick introduction to the basics of <i>lookup</i>.</p>
<p>It can be very powerful and much more complex. Below is a detailed description of its various parts and features.</p> <h2>READLINE INPUT</h2>
<p>The actual keystrokes are read by a readline-ish package that is pretty standard. In addition to just typing away, the following keystrokes are available:</p>
<pre>  ^B  / ^F     move left/right one character on the line
  ^A  / ^E     move to the start/end of the line
  ^H  / ^G     delete one character to the left/right of the cursor
  ^U  / ^K     delete all characters to the left/right of the cursor
  ^P  / ^N     previous/next lines on the history list
  ^L or ^R     redraw the line
  ^D           delete char under the cursor, or EOF if line is empty
  ^space       force romaji conversion (^@ on some systems)
</pre>
<p>If automatic romaji-to-kana conversion is turned on (as it is by default), there are certain situations where the conversion will be done, as we saw above. Lower-case romaji will be converted to hiragana, while upper-case romaji to katakana. This usually won't matter, though, as case folding will treat hiragana and katakana the same in the searches.</p>
<p>In exactly what situations the automatic conversion will be done is intended to be rather intuitive once the basic idea is learned. However, at <i>any time</i>, one can use control-space to convert the ASCII to the left of the cursor to kana. This can be particularly useful when needing to enter kana on a command line (where auto conversion is never done; see below)</p>
 <h2>ROMAJI FLAVOR</h2>
<p>Most flavors of romaji are recognized. Special or non-obvious items are mentioned below. Lowercase are converted to hiragana, uppercase to katakana.</p>
<p>Long vowels can be entered by repeating the vowel, or with‘-’or‘^’.</p>
<p>In situations where an“n”could be vague, as in“na”being な or んあ, use a single quote to force ん. Therefore,「kenichi」→けにち while「ken'ichi」→けんいち.</p>
<p>The romaji has been richly extended with many non-standard combinations such as ふぁ or ちぇ, which are represented in intuitive ways:「fa」→ふぁ,「che」→ちぇ. etc.</p>
<p>Various other mappings of interest:</p>
<pre>  wo →を     we→ゑ      wi→ゐ
  VA →ヴァ   VI→ヴィ    VU→ヴ      VE→ヴェ    VO→ヴォ
  di →ぢ     dzi→ぢ     dya→ぢゃ   dyu→ぢゅ   dyo→ぢょ
  du →づ     tzu→づ     dzu→づ
(the following kana are all smaller versions of the regular kana)
  xa →ぁ     xi→ぃ      xu→ぅ      xe→ぇ      xo→ぉ
  xu →ぅ     xtu→っ     xwa→ゎ     xka→ヵ     xke→ヶ
  xya→ゃ     xyu→ゅ     xyo→ょ
</pre> <h2>INPUT SYNTAX</h2>
<p>Any input line beginning with a space (or whichever character is set as the command-introduction character) is processed as a command to <i>lookup</i> rather than a search spec. <i>Automatic</i> kana conversion is never done on these lines (but <i>forced</i> conversion with control-space may be done at any time).</p>
<p>Other lines are taken as search regular expressions, with the following special cases:</p>
<dl> 
<dt>?</dt> 
<dd>A line consisting of a single question mark will report the current command-introduction character (the default is a space, but can be changed with the“cmdchar”command).</dd> 
<dt>=</dt> 
<dd>If a line begins with‘=’, the line (without the‘=’) is taken as a search regular expression, and no automatic (or internal -- see below) kana conversion is done anywhere on the line (although again, conversion can always be forced with control-space). This can be used to initiate a search where the beginning of the regex is the command-introduction character, or in certain situations where automatic kana conversion is temporarily not desired.</dd> 
<dt>/</dt> 
<dd>A line beginning with‘/’indicates romaji input for the whole line. If automatic kana conversion is turned on, the conversion will be done in real-time, as the romaji is typed. Otherwise it will be done internally once the line is entered. <i>Regardless</i>, the presence of the leading‘/’indicates that any kana (either converted or cut-and-pasted in) should be“fuzzified”if fuzzification is turned on. <p>As an addition to the above, if the line doesn't begin with‘=’or the command-introduction character (and automatic conversion is turned on),‘/’ <i>anywhere</i> on the line initiates automatic conversion for the following word.</p> </dd> 
<dt>[</dt> 
<dd>A line beginning with‘[’is taken to be romaji (just as a line beginning with‘/’, and the converted romaji is subject to fuzzification (if turned on). However, if‘[’is used rather than‘/’, an implied‘&lt;’“beginning of word”is prepended to the resulting kana regex. Also, any ending‘]’on such a line is converted to the“ending of word”specifier‘&gt;’in the resulting regex.</dd>
</dl>
<p>In addition to the above, lines may have certain prefixes and suffixes to control aspects of the search or command:</p>
<dl> 
<dt>!</dt> 
<dd>Various flags can be toggled for the duration of a particular search by prepending a“!!”sequence to the input line. <p>Sequences are shown below, along with commands related to each:</p> <pre> !F! …  Filtration is toggled for this line (filter)
 !M! …  Modification is toggled for this line (modify)
 !w! …  Word-preference mode is toggled for this line (word)
 !c! …  Case folding is toggled for this line (fold)
 !f! …  Fuzzification is toggled for this line (fuzz)
 !W! …  Wildcard-pattern mode is toggled for this line (wildcard)
 !r! …  Raw. Force fuzzification off for this line
 !h! …  Highlighting is toggled for this line (highlight)
 !t! …  Tagging is toggled for this line (tag)
 !d! …  Displaying is on for this line (display)
    </pre> The letters can be combined, as in“!cf!”. <p>The final‘!’ can be omitted if the first character after the sequence is not an ASCII letter.</p> <p>If no letters are given (“!!”).“!f!”is the default.</p> <p>These last two points can be conveniently combined in the common case of“!/romaji”which would be the same as“!f!/romaji”. </p> <p>The special sequence“!?”lists the above, as well as indicates which are currently turned on.</p> <p>Note that the letters accepted in a“!!”sequence are many of the indicators shown by the“files”command.</p> </dd> 
<dt>+</dt> 
<dd>A‘+’prepended to anything above will cause the final search regex to be printed. This can be useful to see when and what kind of fuzzification and/or internal kana conversion is happening. Consider: <pre>  search [edict]&gt; +/わかる
  a match is“わ[ぁあー]*っ?か[ぁあー]*る[ぅうおぉー]*”
    </pre> Due to the“leading”/ the kana is fuzzified, which explains the somewhat complex resulting regex. For comparison, note: <pre>  search [edict]&gt; +わかる 
  a match is“わかる”
  search [edict]&gt; +!/わかる
  a match is“わかる”
    </pre> As the‘+’shows, these are not fuzzified. The first one has no leading‘/’or‘[’to induce fuzzification, while the second has the‘!’line prefix (which is the default version of“!f!”), which toggles fuzzification mode to“off”for that line.</dd> 
<dt>,</dt> 
<dd>The default of all searches and most commands is to work with the first file loaded (<i>edict</i> in these examples). One can change this default (see the“select”command) or, by appending a comma+digit sequence at the end of an input line, force that line to work with another previously-loaded file. An appended“,1”works with first extra file loaded (in these examples, <i>kanjidic</i>). An appended“,2”works with the 2nd extra file loaded, etc. <p>An appended“,0”works with the original first file (and can be useful if the default file has been changed via the“select”command).</p> <p>The following sequence shows a common usage:</p> <pre>  search [edict]&gt; [ときょと]    
  東京都 [とうきょうと] /Tokyo Metropolitan area/
    </pre> cutting and pasting the 都 from above, and adding a“,1”to search <i>kanjidic</i>: <pre>  search [edict]&gt; 都,1
  都 4554 N4769 S11  ..... ト ツ みやこ {metropolis} {capital} 
    </pre>  </dd>
</dl> <h2>FILENAME-LIKE WILDCARD MATCHING</h2>
<p>When wildcard-pattern mode is selected, patterns are considered as extended.Q &quot;*.txt&quot; &quot;-like&quot; patterns. This is often more convenient for users not familiar with regular expressions. To have this mode selected by default, put</p>
<pre>   default wildcard on
</pre>
<p>into your“.lookup”file (see“STARTUP FILE”below).</p>
<p>When wildcard mode is on, only “*”,“?”,“+”,and“.”,are effected. See the entry for the “wildcard”command below for details.</p>
<p>Other features, such as the multiple-pattern searches (described below) and other regular-expression metacharacters are available.</p>
 <h2>MULTIPLE-PATTERN SEARCHES</h2>
<p>You can put multiple patterns in a single search specifier. For example consider</p>
<pre>  search [edict]&gt; china||japan
</pre>
<p>The first part (“china”) will select all lines that have“china”in them. Then, <i>from among those lines</i>, the second part will select lines that have“japan”in them. The“||”is not part of any pattern -- it is <i>lookup</i>'s“pipe”mechanism.</p>
<p>The above example is very different from the single pattern “china|japan”which would select any line that had either“china”<i>or</i>“japan”. With“china||japan”, you get lines that have“china”<i>and then also</i> have“japan”as well.</p>
<p>Note that it is also different from the regular expression“china.*japan”(or the wildcard pattern“china*japan”)which would select lines having“china, then maybe some stuff, then japan”. But consider the case when“japan”comes on the line before“china”. Just for your comparison, the multiple-pattern specifier“china||japan”is pretty much the same as the single regular expression“china.*japan|japan.*china”.</p>
<p>If you use“|!|”instead of“||”, it will mean“...and then lines <i>not</i> matching...”.</p>
<p>Consider a way to find all lines of <i>kanjidic</i> that do have a Halpern number, but don't have a Nelson number:</p>
<pre>    search [edict]&gt; &lt;H\d+&gt;|!|&lt;N\d+&gt;
</pre><p>If you then wanted to restrict the listing to those that <i>also</i> had a“jinmeiyou”marking (<i>kanjidic</i>'s“G9”field) and had a reading of あき, you could make it:</p><pre>    search [edict]&gt; &lt;H\d+&gt;|!|&lt;N\d+&gt;||&lt;G9&gt;||&lt;あき&gt;
A prepended‘+’would explain:
    a match is“&lt;H\d+&gt;”
    and not“&lt;N\d+&gt;”
    and“&lt;G9&gt;”
    and“&lt;あき&gt;”
</pre><p>The“|!|”and“||”can be used to make up to ten separate regular expressions in any one search specification.</p><p>Again, it is important to stress that“||”does not mean“or”(as it does in a C program, or as‘|’does within a regular expression). You might find it convenient to read“||”as“<i>and</i> also”, while reading“|!|”as“but <i>not</i>”.</p>
<p>It is also important to stress that any whitespace around the“||”and“|!|”construct is <i>not</i> ignored, but kept as part of the regex on either side.</p> <h2>COMBINATION SLOTS</h2>
<p>Each file, when loaded, is assigned to a“slot”via which subsequent references to the file are then made. The slot may then be searched, have filters and flags set, etc.</p>
<p>A special kind of slot, called a“combination slot”,rather than representing a single file, can represent multiple previously-loaded slots. Searches against a combination slot (or“combo slot”for short) search all those previously-loaded slots associated with it (called“component slots”). Combo slots are set up with the <i>combine</i> command.</p>
<p>A Combo slot has no filter or modify spec, but can have a local prompt and flags just like normal file slots. The flags, however, have special meanings with combo slots. Most combo-slot flags act as a mask against the component-slot flags; when acted upon as a member of the combo, a component-slot's flag will be disabled if the corresponding combo-slot's flag is disabled.</p>
<p>Exceptions to this are the <i>autokana</i>, <i>fuzz</i>, and <i>tag</i> flags.</p>
<p>The <i>autokana</i> and <i>fuzz</i> flags governs a combo slot exactly the same as a regular file slot. When a slot is searched as a component of a combination slot, the component slot's <i>fuzz</i> (and <i>autokana</i>) flags, or lack thereof, are ignored.</p>
<p>The <i>tag</i> flag is quite different altogether; see the <i>tag</i> command for complete information.</p>
<p>Consider the following output from the <i>files</i> command:</p>
<pre>  ┏━┳━━━━┯━━┳━━━┳━━━━━━━━━━━━━━
  ┃ 0┃F wcfh d│a I ┃ 2762k┃/usr/jfriedl/lib/edict
  ┃ 1┃FM cf  d│a I ┃  705k┃/usr/jfriedl/lib/kanjidic
  ┃ 2┃F  cfh@d│a   ┃    1k┃/usr/jfriedl/lib/local.words
  ┃*3┃FM cfhtd│a   ┃ combo┃kotoba (#2, #0)
  ┗━┻━━━━┷━━┻━━━┻━━━━━━━━━━━━━━
</pre><p>See the discussion of the <i>files</i> command below for basic explanation of the output.</p><p>As can be seen, slot #3 is a <i>combination slot</i> with the name“kotoba”with <i>component slots</i> two and zero. When a search is initiated on this slot, first slot #2“local.words”will be searched, then slot #0“edict”. Because the combo slot's <i>filter</i> flag is <i>on</i>, the component slots' <i>filter</i> flag will remain on during the search. The combo slot's <i>word</i> flag is <i>off</i>, however, so slot #0's <i>word</i> flag will be forced off during the search.</p>
<p>See the <i>combine</i> command for information about creating combo slots.</p> <h2>PAGER</h2>
<p><i>Lookup</i> has a built in pager (a'la <i>more</i>). Upon filling a screen with text, the string</p>
<pre>    --MORE [space,return,c,q]--</pre>
<p>is shown. A space will allow another screen of text; a return will allow one more line. A‘c’ will allow output text to continue unpaged until the next command. A‘q’ will flush output of the current command.</p>
<p>If supported by the OS, <i>lookup's</i> idea of the screen size is automatically set upon startup and window resize. <i>Lookup</i> must know the width of the screen in doing both the horizontal input-line scrolling, and for knowing when a long line wraps on the screen.</p>
<p>The pager parameters can be set manually with the“pager”command.</p> <h2>COMMANDS</h2>
<p>Any line intended to be a command must begin with the command-introduction character (the default is a space, but can be set via the“cmdchar”command). However, that character is not part of the command itself and won't be shown in the following list of commands.</p>
<p>There are a number of commands that work with the <i>selected file</i> or <i>selected slot</i> (both meaning the same thing). The selected file is the one indicated by an appended comma+digit, as mentioned above. If no such indication is given, the default <i>selected file</i> is used (usually the first file loaded, but can be changed with the“select”command).</p>
<p>Some commands accept a <i>boolean</i> argument, such as to turn a flag on or off. In all such cases, a“1”or“on”means to turn the flag on, while a“0”or“off”is used to turn it off. Some flags are per-file (“fuzz”,“fold”, etc.), and a command to set such a flag normally sets the flag for the selected file only. However, the default value inherited by subsequently loaded files can be set by prepending“default”to the command. This is particularly useful in the startup file before any files are loaded (see the section STARTUP FILE).</p>
<p>Items separated by‘|’are mutually exclusive possibilities (i.e. a boolean argument is“1|on|0|off”).</p>
<p>Items shown in brackets (‘[’and‘]’) are optional. All commands that accept a boolean argument to set a flag or mode do so optionally -- with no argument the command will report the current status of the mode or flag.</p>
<p>Any command that allows an argument in quotes (such as load, etc.) allow the use of single or double quotes.</p>
<p>The commands: <br/>
</p>
<dl> 
<dt>[default] autokana [<i>boolean</i>]</dt> 
<dd>Automatic romaji → kana conversion for the <i>selected file</i> is turned on or off (default is on). However, if“default”is specified, the value to be inherited as the default by subsequently-loaded files is set (or reported). <p>Can be temporarily disabled by a prepended‘=’,as described in the INPUT SYNTAX section.</p> </dd> 
<dt>clear|cls</dt> 
<dd>Attempts to clear the screen. If you're using a kterm it'll just output the appropriate tty control sequence. Otherwise it'll try to run the“clear”command.</dd> 
<dt>cmdchar ['<i>one-byte-char</i>']</dt> 
<dd>The default command-introduction character is a space, but it may be changed via this command. The single quotes surrounding the character are required. If no argument is given, the current value is printed. <p>An input line consisting of a single question mark will also print the current value (useful for when you don't know the current value).</p> <p>Woe to the one that sets the command-introduction character to one of the other special input-line characters, such as‘+’,‘/’, etc.</p> </dd> 
<dt>combine [&quot;name&quot;] [ <i>num</i> += ] <i>slotnum</i> ...</dt> 
<dd>Creates or adds file slots to a combination slot (see the COMBINATION SLOTS section for general information). Note that“combo”may be used as the command as well. <p>Assuming for this example that slots 0-2 are loaded with the files <i>curly</i>, <i>moe</i>, and <i>larry</i>, we can create a combination slot that will reference all three:</p> <pre>  combo &quot;three stooges&quot; 2, 0, 1
    </pre> The command will report <pre>  creating combo slot #3 (three stooges): 2 0 1
    </pre> <p>The <i>name</i> is optional, and will appear in the <i>files</i> list, and also maybe be used to specify the slot as an argument to the <i>select</i> command.</p> <p>A search via the newly created combo slot would search in the order specified on the <i>combo</i> command line: first <i>larry</i>, then <i>curly</i>, and finally <i>moe</i>.</p> <p>If you later load another file (say, <i>jeffrey</i> to slot #4), you can then add it to the previously made combo:</p> <pre>  combo 3 += 4
    </pre> (the“+=”wording comes from the C programming language where it means“add on to”). Adding to a combination always adds slots to the end of the list. <p>You can take the opportunity of adding the slot to also change the name, if you like:</p> <pre>  combo &quot;four stooges&quot; 3 += 4
    </pre> The reply would be <pre>  adding to combo slot #3(four stooges): 4</pre> <p>A file slot can be a component of any particular combo slot only once. When reporting the created or added slot numbers, the number will appear in parenthesis if it had already been a member of the list.</p> <p>Furthermore, only <i>file</i> slots can be component members of <i>combo</i> slots. Attempting to combine combo slot <i>X</i> to combo slot <i>Y</i> will result in having <i>X</i>'s component file slots (rater than the combo slot itself) added to <i>Y</i>.</p> </dd> 
<dt>command debug [<i>boolean</i>]</dt> 
<dd>Sets the internal command parser debugging flag on or off (default is off).</dd> 
<dt>debug [<i>boolean</i>]</dt> 
<dd>Sets the internal general-debugging flag on or off (default is off).</dd> 
<dt>describe <i>specifier</i></dt> 
<dd>This command will tell you how a character (or each character in a string) is encoded in the various encoding methods:  <pre>    lookup command&gt;  describe &quot;気&quot;
    “気”as  EUC  is 0xb5a4 (181 164; 265 \244)
          as  JIS  is 0x3524 ( 53  36;  65 \044 &quot;5$&quot;)
          as KUTEN is   2104 ( 0x1504;  25 \004)
          as S-JIS is 0x8b1f (139  31; 213 \037)</pre> <p>The quotes surrounding the character or string to describe are optional. You can also give a regular ASCII character and have the double-width version of the character described.... indicating“A”, for example, would describe“Ａ”. <i>Specifier</i> can also be a four-digit kuten value, in which case the character with that kuten will be described.</p> <p>If a four-digit <i>specifier</i> has a hex digit in it, or if it is preceded by“0x”, the value is taken as a JIS code. You can precede the value by“jis”,“sjis”,“euc”, or“kuten”to force interpretation to the requested code.</p> <p>Finally, <i>specifier</i> can be a string of stripped JIS (JIS w/o the kanji-in and kanji-out codes, or with the codes but without the escape characters in them). For example“F|K\”would describe the two characters 日 and 本.</p> </dd> 
<dt>encoding [euc|sjis|jis]</dt> 
<dd>The same as the -euc, -jis, and -sjis command-line options, sets the encoding method for interactive input and output (or reports the current status). More detail over the output encoding can be achieved with the <i>output encoding</i> command. A separate encoding for input can be set with the <i>input encoding</i> command.</dd> 
<dt>files [ - | long ]</dt> 
<dd>Lists what files are loaded in what slots, and some status information about them, as with: <pre>┃*0┃F wcfh d│a I ┃ 3749k┃/usr/jeff/lib/edict
┃ 1┃FM cf  d│a I ┃  754k┃/usr/jeff/lib/kanjidic
  ┏━┳━━━━━┯━━┳━━━┳━━━━━━━━━━━━━━
  ┃ 0┃F wcf h d │a I ┃ 2762k┃/usr/jfriedl/lib/edict
  ┃ 1┃FM cf   d │a I ┃  705k┃/usr/jfriedl/lib/kanjidic
  ┃ 2┃F  cfWh@d │a   ┃    1k┃/usr/jfriedl/lib/local.words
  ┃*3┃FM cf htd │a   ┃ combo┃kotoba (#2, #0)
  ┃ 4┃   cf   d │a   ┃  205k┃/usr/dict/words
  ┗━┻━━━━━┷━━┻━━━┻━━━━━━━━━━━━━━
    </pre> The first section is the slot number, with a“*”beside the <i>default slot</i> (as set by the <i>select</i> command). <p>The second section shows per-slot flags and status. Letters are shown if the flag is on, omitted if off. In the list below, related commands are given for each item:</p> <pre>  F … if there is a filter {but '#' if disabled}. (filter)
  M … if there is a modify spec {but '%' if disabled}. (modify)
  w … if word-preference mode is turned on. (word)
  c … if case folding is turned on. (fold)
  f … if fuzzification is turned on. (fuzz)
  W … if wildcard-pattern mode is turned on (wildcard)
  h … if highlighting is turned on. (highlight)
  t … if there is a tag {but @ if disabled} (tag)
  d … if found lines should be displayed (display)
  ─────────────────────────────────
  a … if autokana is turned on (autokana)
  P … if there is a file-specific local prompt (prompt)
  I … if the file is loaded with a precomputed index (load)
  d … if the display flag is on (display)</pre> Note that the letters in the upper section directly correspond to the“!!”sequence characters described in the INPUT SYNTAX section. <p>If there is a digit at the end of the flag section, it indicates that only #/10 of the file is actually loaded into memory (as opposed to the file having been completely loaded). Unloaded files will be loaded while <i>lookup</i> is idle, or when first used.</p> <p>If the slot is a combination slot (as slot #3 is in the example above), that is noted in the third section, and the combination name and component slot numbers are noted in the fourth. Also, for combination slots (which have no <i>filter</i> or <i>modify</i> specifications, only the flags), <i>F</i> and/or <i>M</i> are shown if the corresponding mode is allowed during searches via the combo slot. See the <i>tag</i> command for info about <i>t</i> with respect to combination slots.</p> <p>If an argument (either“-”or“long”will work) is given to the command, a short message about what the flags mean is also printed.</p> </dd> 
<dt>filter [&quot;<i>label</i>&quot;] [!] /<i>regex</i>/[i]</dt> 
<dd>Sets the filter for the <i>selected slot</i> (which must contain a file and not a combination). If a filter is set and active for a file, any line matching the given <i>regex</i> is filtered from the output (if the‘!’is put before the <i>regex</i>, any line <i>not</i> matching the regex is filtered). The <i>label ,</i> which isn't required, merely acts as documentation in various diagnostics. <p>As an example, consider that <i>edict</i> lines often have“(pn)”on them to indicate that the given English is a place name. Often these place names can be a bother, so it would be nice to elide them from the output unless specifically requested. Consider the example:</p> <pre>  lookup command&gt;  filter &quot;name&quot; /(pn)/
  search [edict]&gt; [きの]               
  機能 [きのう] /function/faculty/
  帰納 [きのう] /inductive/
  昨日 [きのう] /yesterday/
  ≪3 &quot;name&quot; lines filtered≫
    </pre> In the example,‘/’characters are used to delimit the start and stop of the regex (as is common with many programs). However, any character can be used. A final‘i’, if present, indicates that the regex should be applied in a case-insensitive manner. <p>The filter, once set, can be enabled or disabled with the other form of the“filter”command (described below). It can also be temporarily turned off (or, if disabled, temporarily turned on) by the“!F!”line prefix.</p> <p>Filtered lines can optionally be saved and then displayed if you so desire. See the“saved list size”and“show”commands.</p> <p>Note that if you have saving enabled and only one line would be filtered, it is simply printed at the end (rather than print a one line message about how one line was filtered).</p> <p>By the way, a better“name”filter for <i>edict</i> would be:</p> <pre>  filter &quot;name&quot; #^[^/]+/[^/]*&lt;p[ln]&gt;[^/]*/$#
    </pre> as it would filter all entries that had only one English section, that section being a name. It is also an example of using something other than‘/’to delimit a regex, as it makes things a bit easier to read.</dd> 
<dt>filter [<i>boolean</i>]</dt> 
<dd>Enables or disables the filter for the <i>selected slot</i>. If no argument is given, displays the current filter and status.</dd> 
<dt>[default] fold [<i>boolean</i>]</dt> 
<dd>The <i>selected slot</i>'s case folding is turned on or off (default is on), or reported if no argument given. However, if“default”is specified, the value to be inherited as the default by subsequently-loaded files is set (or reported). <p>Can be temporarily toggled by the“!c!”line prefix.</p> </dd> 
<dt>[default] fuzz [<i>boolean</i>]</dt> 
<dd>The <i>selected slot</i>'s fuzzification is turned on or off (default is on), or reported if no argument given. However, if“default”is specified, the value to be inherited as the default by subsequently-loaded files is set (or reported). <p>Can be temporarily toggled by the“!f!”line prefix.</p> </dd> 
<dt>help [<i>regex</i>]</dt> 
<dd>Without an argument gives a short help list. With an argument, lists only commands whose help string is picked up by the given <i>regex</i>.</dd> 
<dt>[default] highlight [<i>boolean</i>]</dt> 
<dd>Sets matched-string highlighting on or off for the <i>selected slot</i> (default off), or reports the current status if no argument is given. However, if“default”is specified, the value to be inherited as the default by subsequently-loaded files is set (or reported). <p>If on, shows in bold or reverse video (see below) that part of the line which was matched by the search <i>regex</i>. If multiple regexes were given, that part matched by the first regex is show.</p> <p>Note that a regex might match a portion of a line which is later removed by a <i>modify</i> parameter. In this case, no highlighting is done.</p> <p>Can be temporarily toggled by the“!h!”line prefix.</p>   </dd> 
<dt>highlight style [<i>bold</i> | <i>inverse</i> | <i>standout</i> | <i>&lt;___&gt;</i>]</dt> 
<dd>Sets the style of highlighting for when highlighting is done. <i>Inverse</i> (inverse video) and <i>standout</i> are the same. The default is <i>bold</i>. You can also give an HTML tag, such as“&lt;BOLD&gt;”and items will be wrapped by &lt;BOLD&gt;...&lt;/BOLD&gt;. This would be particularly useful when the output is going to a CGI, as when lookup has been built in a server configuration. <p>Note that the highlighting is affected by using raw VT100/xterm control sequences. This isn't particularly very nice if your terminal doesn't understand them. Sorry.</p>  </dd> 
<dt>if {<i>expression</i>} <i>command...</i></dt> 
<dd> <p>If the evaluated <i>expression</i> is non-zero, the <i>command</i> will be executed.</p> <p>Note that {} rather than () surround the <i>expression</i>.</p> <p><i>Expression</i> may be comprised of numbers, operators, parenthesis, etc. In addition to the normal +, -, *, and /, are:</p> <pre>   !<i>x</i>  … yields 0 if <i>x</i> is non-zero, 1 if <i>x</i> is zero.
   <i>x</i> &amp;&amp; <i>y</i> … 
   !<i>x</i>    …‘not’Yields 1 if <i>x</i> is zero, 0 if non-zero.
   <i>x</i> &amp; <i>y</i> …‘and’Yields 1 if both <i>x</i> and <i>y</i> are non-zero, 0 otherwise.
   <i>x</i> | <i>y</i> …‘or’ Yields 1 if <i>x</i> or <i>y</i> (or both) is non-zero, 0 otherwise
    </pre> <p>There may also be the special tokens <i>true</i> and <i>false</i> which are 1 and 0 respectively.</p> <p>There are also <i>checked</i>, <i>matched</i>, <i>printed</i>, <i>nonword</i>, and <i>filtered</i> which correspond to the values printed by the <i>stats</i> command.</p> <p>An example use might be the following kind of thing in an computer-generated script:</p>  <pre>  !d!expect this line
  if {!printed} msg Oops! couldn't find &quot;expect this line&quot;
    </pre>  </dd> 
<dt>input encoding [ euc | sjis ]</dt> 
<dd>Used to set (or report) what encoding to use when 8-bit bytes are found in the interactive input (all flavors of JIS are always recognized). Also see the <i>encoding</i> and <i>output encoding</i> commands.</dd> 
<dt>limit [<i>value</i>]</dt> 
<dd>Sets the number of lines to print during any search before aborting (or reports the current number if no value given). Default is 100. <p>Output limiting is disabled if set to zero.</p>  </dd> 
<dt>log [ to [+] <i>file</i> ]</dt> 
<dd>Begins logging the program output to <i>file</i> (the Japanese encoding method being the same as for screen output). If“+”is given, the log is appended to any text that might have previously been in <i>file</i>, in which case a leading dashed line is inserted into the file. <p>If no arguments are given, reports the current logging status.</p> </dd> 
<dt>log - | off</dt> 
<dd>If only“-”or <i>off</i> is given, any currently-opened log file is closed.</dd> 
<dt>load [-now|-whenneeded] &quot;<i>filename</i>&quot;</dt> 
<dd>Loads the named file to the next available slot. If a precomputed index is found (as“<i>filename</i>.jin”)it is loaded as well. Otherwise, an index is generated internally. <p>The file to be loaded (and the index, if loaded) will be loaded during idle times. This allows a startup file to list many files to be loaded, but not have to wait for each of them to load in turn. Using the “-now”flag causes the load to happen immediately, while using the “-whenneeded”option (can be shortened to “-wn”)causes the load to happen only when the slot is first accessed.</p> <p>Invoke <i>lookup</i> as</p> <pre>   % lookup -writeindex <i>filename</i></pre> to generate and write an index file, which will then be automatically used in the future. <p>If the file has already been loaded, the file is not re-read, but the previously-read file is shared. The new slot will, however, have its own separate flags, prompt, filter, etc.</p> </dd> 
<dt>modify /<i>regex</i>/<i>replace</i>/[ig]</dt> 
<dd>Sets the <i>modify</i> parameter for the <i>selected file</i>. If a file has a modify parameter associated with it, each line selected during a search will have that part of the line which matches <i>regex</i> (if any) replaced by the <i>replacement</i> string before being printed. <p>Like the <i>filter</i> command, the delimiter need not be‘/’; any non-space character is fine. If a final‘i’is given, the regex is applied in a case-insensitive manner. If a final‘g’is given, the replacement is done to all matches in the line, not just the first part that might match <i>regex</i>.</p> <p>The <i>replacement</i> may have embedded“1”, etc. in it to refer to parts of the matched text (see the tutorial on regular expressions).</p> <p>The modify parameter, once set, may be enabled or disabled with the other form of the modify command (described below). It may also be temporarily toggled via the“!m!”line prefix.</p> <p>A silly example for the ultra-nationalist might be:</p> <pre>  modify /&lt;Japan&gt;/Dainippon Teikoku/g</pre> So that a line such as <pre>  日銀 [にちぎん] /Bank of Japan/
would come out as
  日銀 [にちぎん] /Bank of Dainippon Teikoku/
    </pre> As a real example of the modify command with <i>kanjidic</i>, consider that it is likely that one is not interested in all the various fields each entry has. The following can be used to remove the info on the U, N, Q, M, E, B, C, and Y fields from the output: <pre>  modify /( [UNQMECBY]\S+)+//g,1
    </pre> It's sort of complex, but works. Note that here the <i>replacement</i> part is empty, meaning to just remove those parts which matched. The result of such a search of 日 would normally print <pre>    日 467c U65e5 N2097 B72 B73 S4 G1 H3027 F1 Q6010.0 MP5.0714 ＼
    MN13733 E62 Yri4 P3-3-1 ニチ ジツ ひ -び -か {day}
    </pre> but with the above modify spec, appears more simply as <pre>    日 467c S4 G1 H3027 F1 P3-3-1 ニチ ジツ ひ -び -か {day}
    </pre> </dd> 
<dt>modify [<i>boolean</i>]</dt> 
<dd>Enables or disables the modify parameter for the <i>selected file</i>, or report the current status if no argument is given.</dd> 
<dt>msg <i>string</i></dt> 
<dd>The given <i>string</i> is printed. <p>Most likely used in a script as the target command of an <i>if</i> command.</p> </dd> 
<dt>output encoding [ euc | sjis | jis...]</dt> 
<dd>Used to set exactly what kind of encoding should be used for program output (also see the <i>input encoding</i> command). Used when the <i>encoding</i> command is not detailed enough for one's needs. <p>If no argument is given, reports the current output encoding. Otherwise, arguments can usually be any reasonable dash-separated combination of:</p> </dd>
</dl> <dl> 
<dt>euc    </dt> 
<dd>Selects EUC for the output encoding.</dd> 
<dt>sjis   </dt> 
<dd>Selects Shift-JIS for the output encoding.</dd> 
<dt>jis[78|83|90][-ascii|-roman]</dt> 
<dd>Selects JIS for the output encoding. If no year (78, 83, or 90) given, 78 is used. Can optionally specify that“English”should be encoded as regular <i>ASCII</i> (the default when JIS selected) or as <i>JIS-ROMAN</i>.</dd> 
<dt>212   </dt> 
<dd>Indicates that JIS X0212-1990 should be supported (ignored for Shift-JIS output).</dd> 
<dt>no212   </dt> 
<dd>Indicates that JIS X0212-1990 should be not be supported (default setting). This places JIS X0212-1990 characters under the domain of <i>disp</i>, <i>nodisp</i>, <i>code</i>, or <i>mark</i> (described below).</dd> 
<dt>hwk   </dt> 
<dd>Indicates that <i>h</i>alf <i>w</i>idth <i>k</i>ana should be left as-is (default setting).</dd> 
<dt>nohwk   </dt> 
<dd>Indicates that <i>h</i>alf <i>w</i>idth <i>k</i>ana should be stripped from the output. <i>(not yet implemented).</i></dd> 
<dt>foldhwk   </dt> 
<dd>Indicates that <i>h</i>alf <i>w</i>idth <i>k</i>ana should be folded to their full-width counterparts. <i>(not yet implemented).</i></dd> 
<dt>disp   </dt> 
<dd>Indicates that <i>non-displayable</i> characters (such as JIS X0212-1990 while the output encoding method is Shift-JIS) should be passed along anyway (most likely resulting in screen garbage).</dd> 
<dt>nodisp   </dt> 
<dd>Indicates that <i>non-displayable</i> characters should be quietly stripped from the output.</dd> 
<dt>code   </dt> 
<dd>Indicates that <i>non-displayable</i> characters should be printed as their octal codes (default setting).</dd> 
<dt>mark   </dt> 
<dd>Indicates that <i>non-displayable</i> characters should be printed as“★”. </dd>
</dl>
<p>Of course, not all options make sense in all combinations, or at all times. When the current (or new) output encoding is reported, a complete and exact specifier representing the output encoding selected. An example might be“jis78-ascii-no212-hwk-code”. </p> <dl> 
<dt>pager [ <i>boolean</i> | <i>size</i> ]</dt> 
<dd>Turns on or off an output pager, sets it's idea of the screen size, or reports the current status. <p><i>Size</i> can be a single number indicating the number of lines to be printed between“MORE?”prompts (usually a few lines less than the total screen height, the default being 20 lines). It can also be two numbers in the form“#x#”where the first number is the width (in half-width characters; default 80) and the second is the lines-per-page as above.</p> <p>If the pager is on, every page of output will result in a“MORE?”prompt, at which there are four possible responses. A space will allow one more full page to print. A return will allow one more line. A‘c’(for“continue”) will all the rest of the output (for the current command) to proceed without pause, while a‘q’(for“quit”) will flush the output for the current command.</p> <p>If supported by the OS, the pager size parameters are set appropriately from the window size upon startup or window resize.</p> <p>The default pager status is“off”. </p> </dd> 
<dt>[local] prompt &quot;<i>string</i>&quot;</dt> 
<dd>Sets the prompt string. If“local”is indicated, sets the prompt string for the <i>selected slot</i> only. Otherwise, sets the global default prompt string. <p>Prompt strings may have the special %-sequences shown below, with related commands given in parenthesis:</p> <pre>   %N … the <i>default slot</i>'s file or combo name.
   %n … like %N, but any leading path is not shown if a filename.
   %# … the <i>default slot</i>'s number.
   %S … the“command-introduction”character (cmdchar)
   %0 … the running program's name
   %F='<i>string</i>' … <i>string</i> shown if filtering enabled (filter)
   %M='<i>string</i>' … <i>string</i> shown if modification enabled (modify)
   %w='<i>string</i>' … <i>string</i> shown if word mode on (word)
   %c='<i>string</i>' … <i>string</i> shown if case folding on (fold)
   %f='<i>string</i>' … <i>string</i> shown if fuzzification on (fuzz).
   %W='<i>string</i>' … <i>string</i> shown if wildcard-pat. mode on (wildcard).
   %d='<i>string</i>' … <i>string</i> shown if displaying on (display).
   %C='<i>string</i>' … <i>string</i> shown if currently entering a command.
   %l='<i>string</i>' … <i>string</i> shown if logging is on (log).
   %L … the name of the current output log, if any (log)
    </pre> For the tests (%f, etc), you can put‘!’just after the‘%’to reverse the sense of the test (i.e. %!f=&quot;no fuzz&quot;). The reverse of %F is if a filter is installed but disabled (i.e. <i>string</i> will never be shown if there is no filter for the default file). The modify %M works comparably. <p>Also, you can use an alternative form for the items that take an argument string. Replacing the quotes with parentheses will treat <i>string</i> as a recursive prompt specifier. For example, the specifier</p> <pre>	%C='command'%!C(%f='fuzzy 'search:)
    </pre> would result in a“command”prompt if entering a command, while it would result in either a“fuzzy search:”or a“search:”prompt if not entering a command. The parenthesized constructs may be nested. <p>Note that the letters of the test constructs are the same as the letters for the“!!”sequences described in INPUT SYNTAX.</p> <p>An example of a nice prompt command might be:</p> <pre>        prompt &quot;%C(%0 command)%!C(%w'*'%!f'raw '%n)&gt; &quot;
    </pre> With this prompt specification, the prompt would normally appear as“<i>filename</i>&gt; ”but when fuzzification is turned off as“raw <i>filename</i>&gt; ”. And if word-preference mode is on, the whole thing has a“*”prepended. However if a command is being entered, the prompt would then become“<i>name</i> command”, where <i>name</i> was the program's name (system dependent, but most likely“lookup”). <p>The default prompt format string is“%C(%0 command)%!C(search [%n])&gt; ”. </p> </dd> 
<dt>regex debug [<i>boolean</i>]</dt> 
<dd>Sets the internal regex debugging flag (turn on if you want billions of lines of stuff spewed to your screen).</dd> 
<dt>saved list size [<i>value</i>]</dt> 
<dd>During a search, lines that match might be elided from the output due to filters or word-preference mode. This command sets the number of such lines to remember during any one search, such that they may be later displayed (before the next search) by the <i>show</i> command. <p>The default is 100.</p> </dd> 
<dt>select [ <i>num</i> | <i>name</i> | . ]</dt> 
<dd>If <i>num</i> is given, sets the <i>default slot</i> to that slot number. If <i>name</i> is given, sets the <i>default slot</i> to the first slot found with a file (or combination) loaded with that name. The incantation“select .”merely sets the default slot to itself, which can be useful in script files where you want to indicate that any subsequent flags changes should work with whatever file was the default at the time the script was <i>source</i>d. <p>If no argument is given, simply reports the current <i>default slot</i> (also see the <i>files</i> command).</p> <p>In command files loaded via the <i>source</i> command, or as the startup file, commands dealing with per-slot items (flags, local prompt, filters, etc.) work with the file or slot last <i>select</i>ed. The last such selected slot remains selected once the load is complete.</p> <p>Interactively, the default slot will become the <i>selected slot</i> for subsequent searches and commands that aren't augmented with an appended“,#”(as described in the INPUT SYNTAX section).</p> </dd> 
<dt>show</dt> 
<dd>Shows any lines elided from the previous search (either due to a <i>filter</i> or <i>word-preference mode</i>). <p>Will apply any modifications (see the“modify”command) if modifications are enabled for the file. You can use the“!m!”line prefix as well with this command (in this case, put the“!m!”<i>before</i> the command-indicator character).</p> <p>The length of the list is controlled by the“saved list size”command.</p>   </dd> 
<dt>source &quot;<i>filename</i>&quot;</dt> 
<dd>Commands are read from <i>filename</i> and executed. <p>In the file, all lines beginning with“#”are ignored as comments (note that comments must appear on a line by themselves, as“#”is a reasonable character to have within commands).</p> <p>Lines whose first non-blank characters is“=”,“!”,or“+”are considered searches, while all other non-blank lines are considered <i>lookup</i> commands. Therefore, there is no need for lines to begin with the command-introduction character. However, leading whitespace is always OK.</p> <p>For search lines, take care that any trailing whitespace is deleted if undesired, as trailing whitespace (like all non-leading whitespace) is kept as part of the regular expression.</p> <p>Within a command file, commands that modify per-file flags and such always work with the most-recently loaded (or selected) file. Therefore, something along the lines of</p> <pre>  load &quot;my.word.list&quot;
  set word on
  load &quot;my.kanji.list&quot;
  set word off
  set local prompt &quot;enter kanji&gt; &quot;
    </pre> would word as might make intuitive sense. <p>Since a script file must have a <i>load</i>, or <i>select</i> before any per-slot flag is set, one can use“select .”to facilitate command scripts that are to work with“the current slot”.</p> </dd> 
<dt>spinner [<i>value</i>]</dt> 
<dd>Set the value of the spinner (A silly little feature). If set to a non-zero value, will cause a spinner to spin while a file is being checked, one increment per <i>value</i> lines in the file actually checked against the search specifier. Default is off (i.e. zero).</dd> 
<dt>stats</dt> 
<dd>Shows information about how many lines of the text file were checked against the last search specifier, and how many lines matched and were printed.</dd> 
<dt>tag [<i>boolean</i>] [&quot;<i>string</i>&quot;]</dt> 
<dd>Enable, disable, or set the tag for the <i>selected slot</i>. <p>If the slot is not a combination slot, a tag <i>string</i> may be set (the quotes are required).</p> <p>If a tag string is set and enabled for a file, the string is prepended to each matching output line printed.</p> <p>Unlike the <i>filter</i> and <i>modify</i> commands which automatically enable the function when a parameter is set, a <i>tag</i> is not automatically enabled when set. It can be enabled while being set via“'tag”onor could be enabled subsequently via just“tag on” If the selected slot is a combination slot, only the enable/disable status may be changed (on by default). No tag string may be set.</p> <p>The reason for the special treatment lies in the special nature of how tags work in conjunction with combination files.</p> <p>During a search when the selected slot is a combination slot, each file which is a member of the combination has its per-file flags disabled if their corresponding flag is disabled in the original combination slot. This allows the combination slot's flags to act as a“mask”to blot out each component file's per-file flags.</p> <p>The tag flag, however, is special in that the component file's tag flag is turned <i>on</i> if the combination slot's tag flag is turned on (and, of course, the component file has a tag string registered).</p> <p>The intended use of this is that one might set a (disabled) tag to a file, yet <i>direct</i> searches against that file will have no prepended tag. However, if the file is searched as part of a combination slot (and the combination slot's tag flag is on), the tag <i>will</i> be prepended, allowing one to easily understand from which file an output line comes.</p> </dd> 
<dt>verbose [<i>boolean</i>]</dt> 
<dd>Sets verbose mode on or off, or reports the current status (default on). Many commands reply with a confirmation if verbose mode is turned on.</dd> 
<dt>version</dt> 
<dd>Reports the current version of the program.</dd> 
<dt>[default] wildcard [<i>boolean</i>]</dt> 
<dd>The <i>selected slot</i>'s patterns are considerd wildcard patterns if turned on, regular expressions if turned off. The current status is reported if no argument given. However, if“default”is specified, the pattern-type to be inherited as the default by subsequently-loaded files is set (or reported). <p>Can be temporarily toggled by the“!W!”line prefix.</p> <p>When wildcard patterns are selected, the changed metacharacters are:“*”means“any stuff”,“?”means“any one character”,while“+”and“.”become unspecial. Other regex items such as“|”,“(”,“[”,etc. are unchanged.</p> <p>What“*”and“?”will actually match depends upon the status of word-mode, as well as on the pattern itself. If word-mode is on, or if the pattern begins with the start-of-word“&lt;”or“[”,only non-spaces will be matched. Otherwise, any character will be matched.</p> <p>In summary,when wildcard mode is on, the input pattern is effected in the following ways:</p> <pre>   * is changed to the regular expression .* or 
   ? is changed to the regular expression . or 
   + is changed to the regular expression +
   . is changed to the regular expression .
    </pre>  <p>Because filename patterns are often called“filename globs”,the command“glob”can be used in place of“wildcard”.</p> </dd> 
<dt>[default] word|wordpreference [<i>boolean</i>]</dt> 
<dd>The selected file's word-preference mode is turned on or off (default is off), or reports the current setting if no argument is specified. However, if“default”is specified, the value to be inherited as the default by subsequently-loaded files is set (or reported). <p>In word-preference mode, entries are searched for <i>as if</i> the search regex had a leading‘&lt;’and a trailing‘&gt;’, resulting in a list of entries with a whole-word match of the regex. However, if there are none, but there <i>are</i> non-word entries, the non-word entries are shown (the“saved list”is used for this -- see that command). This make it an“if there are whole words like this, show me, otherwise show me whatever you've got”mode.</p> <p>If there are both word and non-word entries, the non-word entries are remembered in the saved list (rather than any possible filtered entries being remembered there).</p> <p>One caveat: if a search matches a line in more than one place, and the first is <i>not</i> a whole-word, while one of the others <i>is</i>, the line will be listed considered non-whole word. For example, the search「japan」with word-preference mode on will not list an entry such as“/Japanese/language in Japan/”, as the first“Japan”is part of“Japanese”and not a whole word. If you really need just whole-word entries, use the‘&lt;’and‘&gt;’yourself.</p> <p>The mode may be temporarily toggled via the“!w!”line prefix.</p> <p>The rules defining what lines are filtered, remembered, discarded, and shown for each permutation of search are rather complex, but the end result is rather intuitive.</p> </dd> 
<dt>quit | leave | bye | exit</dt> 
<dd>Exits the program.</dd>
</dl> <h2>STARTUP FILE</h2>
<p>If the file“~/.lookup”is present, commands are read from it during <i>lookup</i> startup.</p>
<p>The file is read in the same way as the <i>source</i> command reads files (see that entry for more information on file format, etc.)</p>
<p>However, if there had been files loaded via command-line arguments, commands within the startup file to load files (and their associated commands such as to set per-file flags) are ignored.</p>
<p>Similarly, any use of the command-line flags -euc, -jis, or -sjis will disable in the startup file the commands dealing with setting the input and/or output encodings.</p>
<p>The special treatment mentioned in the above two paragraphs only applies to commands within the startup file itself, and does not apply to commands in command-files that might be <i>source</i>d from within the startup file.</p>
<p>The following is a reasonable example of a startup file:</p>
<pre>  ## turn verbose mode off during startup file processing
  verbose off
  prompt &quot;%C([%#]%0)%!C(%w'*'%!f'raw '%n)&gt; &quot;
  spinner 200
  pager on
  ## The filter for edict will hit for entries that
  ## have only one English part, and that English part
  ## having a pl or pn designation.
  load ~/lib/edict
  filter &quot;name&quot; #^[^/]+/[^/]*&lt;p[ln]&gt;[^/]*/$#
  highlight on
  word on
  ## The filter for kanjidic will hit for entries without a
  ## frequency-of-use number.  The modify spec will remove
  ## fields with the named initial code (U,N,Q,M,E, and Y)
  load ~/lib/kanjidic
  filter &quot;uncommon&quot; !/&lt;F\d+&gt;/
  modify /( [UNQMEY])+//g
  ## Use the same filter for my local word file,
  ## but turn off by default.
  load ~/lib/local.words
  filter &quot;name&quot; #^[^/]+/[^/]*&lt;p[ln]&gt;[^/]*/$#
  filter off
  highlight on
  word on
  ## Want a tag for my local words, but only when
  ## accessed via the combo below
  tag off &quot;》&quot;
  combine &quot;words&quot; 2 0
  select words
  ## turn verbosity back on for interactive use.
  verbose on
</pre> <h2>COMMAND-LINE ARGUMENTS</h2>
<p>With the use of a startup file, command-line arguments are rarely needed. In practical use, they are only needed to create an index file, as in:</p>
<pre>    lookup -write <i>textfile</i>
</pre>
<p>Any command line arguments that aren't flags are taken to be files which are loaded in turn during startup. In this case, any“load”,“filter”, etc. commands in the startup file are ignored.</p>
<p>The following flags are supported:</p>
<dl> 
<dt>-help   </dt> 
<dd>Reports a short help message and exits.</dd> 
<dt>-write  Creates index files for the named files and exits. No</dt> 
<dd><i>startup file</i> is read.</dd> 
<dt>-euc   </dt> 
<dd>Sets the input and output encoding method to EUC (currently the default). Exactly the same as the“encoding euc”command.</dd> 
<dt>-jis   </dt> 
<dd>Sets the input and output encoding method to JIS. Exactly the same as the“encoding jis”command.</dd> 
<dt>-sjis   </dt> 
<dd>Sets the input and output encoding method to Shift-JIS. Exactly the same as the“encoding sjis”command.</dd> 
<dt>-v -version</dt> 
<dd>Prints the version string and exits.</dd> 
<dt>-norc   </dt> 
<dd>Indicates that the startup file should not be read.</dd> 
<dt>-rc <i>file</i></dt> 
<dd>The named file is used as the startup file, rather than the default“~/.lookup”. It is an error for the file not to exist.</dd> 
<dt>-percent <i>num</i></dt> 
<dd>When an index is built, letters that appear on more than <i>num</i> percent (default 50) of the lines are elided from the index. The thought is that if a search will have to check most of the lines in a file anyway, one may as well save the large amount of space in the index file needed to represent that information, and the time/space tradeoff shifts, as the indexing of oft-occurring letters provides a diminishing return. <p>Smaller indexes can be made by using a smaller number.</p> </dd> 
<dt>-noindex</dt> 
<dd>Indicates that any files loaded via the command line should not be loaded with any precomputed index, but recalculated on the fly.</dd> 
<dt>-verbose</dt> 
<dd>Has metric tons of stats spewed whenever an index is created.</dd> 
<dt>-port ###</dt> 
<dd>For the (undocumented) server configuration only, tells which port to listen on.  </dd>
</dl> <h2>OPERATING SYSTEM CONSIDERATIONS</h2>
<p>I/O primitives and behaviors vary with the operating system. On my operating system, I can“read”a file by mapping it into memory, which is a pretty much instant procedure regardless of the size of the file. When I later access that memory, the appropriate sections of the file are automatically read into memory by the operating system as needed.</p>
<p>This results in <i>lookup</i> starting up and presenting a prompt very quickly, but causes the first few searches that need to check a lot of lines in the file to go more slowly (as lots of the file will need to be read in). However, once the bulk of the file is in, searches will go very fast. The win here is that the rather long file-load times are amortized over the first few (or few dozen, depending upon the situation) searches rather than always faced right at command startup time.</p>
<p>On the other hand, on an operating system without the mapping ability, <i>lookup</i> would start up very slowly as all the files and indexes are read into memory, but would then search quickly from the beginning, all the file already having been read.</p>
<p>To get around the slow startup, particularly when many files are loaded, <i>lookup</i> uses <i>lazy loading</i> if it can: a file is not actually read into memory at the time the <i>load</i> command is given. Rather, it will be read when first actually accessed. Furthermore, files are loaded while <i>lookup</i> is idle, such as when waiting for user input. See the <i>files</i> command for more information.</p> <h2>REGULAR EXPRESSIONS, A BRIEF TUTORIAL</h2>
<p><i>Regular expressions</i> (“regex”for short) are a“code”used to indicate what kind of text you're looking for. They're how one searches for things in the editors“vi”,“stevie”,“mifes”etc., or with the grep commands. There are differences among the various regex flavors in use -- I'll describe the flavor used by <i>lookup</i> here. Also, in order to be clear for the common case, I might tell a few lies, but nothing too heinous.</p>
<p>The regex「a」means“any line with an‘a’in it.” Simple enough.</p>
<p>The regex「ab」means“any line with an‘a’immediately followed by a‘b’”. So the line</p>
<pre>    I am feeling flabby</pre><p>would“match”the regex「ab」because, indeed, there's an“ab”on that line. But it wouldn't match the line</p><pre>    this line has no a followed _immediately_ by a b
</pre><p>because, well, what the lines says is true.</p><p>In most cases, letters and numbers in a regex just mean that you're looking for those letters and numbers in the order given. However, there are some special characters used within a regex.</p>
<p>A simple example would be a period. Rather than indicate that you're looking for a period, it means“any character”. So the silly regex「.」would mean“any line that has any character on it.”Well, maybe not so silly... you can use it to find non-blank lines.</p>
<p>But more commonly it's used as part of a larger regex. Consider the regex「gray」. It wouldn't match the line</p>
<pre>    The sky was grey and cloudy.
</pre><p>because of the different spelling (grey vs. gray). But the regex「gr.y」asks for“any line with a‘g’,‘r’, some character, and then a‘y’”. So this would get“grey”and“gray”. A special construct somewhat similar to‘.’would be the <i>character class</i>. A character class starts with a‘[’and ends with a‘]’, and will match any character given in between. An example might be</p><pre>    gr[ea]y
</pre><p>which would match lines with a‘g’,‘r’, an‘e’<i>or</i> an‘a’, and then a‘y’. Inside a character class you can list as many characters as you want to.</p><p>For example the simple regex「x[0123456789]y」would match any line with a digit sandwiched between an‘x’and a‘y’.</p>
<p>The order of the characters within the character class doesn't really matter...「[513467289]」would be the same as「[0123456789]」.</p>
<p>But as a short cut, you could put「[0-9]」instead of「[0123456789]」. So the character class「[a-z]」would match any lower-case letter, while the character class「[a-zA-Z0-9]」would match any letter or digit.</p>
<p>The character‘-’is special within a character class, but only if it's not the first thing. Another character that's special in a character class is‘^’, if it <i>is</i> the first thing. It“inverts”the class so that it will match any character <i>not</i> listed. The class「[^a-zA-Z0-9]」would match any line with spaces or punctuation on them.</p>
<p>There are some special short-hand sequences for some common character classes. The sequence「\d」means“digit”, and is the same as「[0-9]」. 「\w」means“word element”and is the same as「[0-9a-zA-Z_]」. 「\s」means“space-type thing”and is the same as「[ \t]」(「\t」means tab).</p>
<p>You can also use「\D」,「\W」, and「\S」to mean things <i>not</i> a digit, word element, or space-type thing.</p>
<p>Another special character would be‘?’. This means“maybe one of whatever was just before it, not is fine too”. In the regex 「bikes? for rent」, the“whatever”would be the‘s’, so this would match lines with either“bikes for rent”or“bike for rent”. </p>
<p>Parentheses are also special, and can group things together. In the regex</p>
<pre>big (fat harry)? deal
</pre><p>the“whatever”for the‘?’would be“fat harry”. But be careful to pay attention to details... this regex would match</p><pre>    I don't see what the big fat harry deal is!</pre><p>but <i>not</i></p><pre>    I don't see what the big deal is!</pre>
<p>That's because if you take away the“whatever”of the‘?’, you end up with</p>
<pre>    big  deal</pre><p>Notice that there are <i>two</i> spaces between the words, and the regex didn't allow for that. The regex to get either line above would be</p><pre>    big (fat harry )?deal</pre><p>or</p><pre>    big( fat harry)? deal</pre><p>Do you see how they're essentially the same?</p><p>Similar to‘?’is‘*’, which means“any number, including none, of whatever's right in front”. It more or less means that whatever is tagged with‘*’is allowed, but not required, so something like</p>
<pre>    I (really )*hate peas</pre><p>would match“I hate peas”,“I really hate peas!”,“I really really hate peas”, etc.</p><p>Similar to both‘?’and‘*’is‘+’, which means“at least one of whatever just in front, but more is fine too”. The regex「mis+pelling」would match“mi<i>s</i>pelling”,“mi<i>ss</i>pelling”,“mi<i>sss</i>pelling”, etc. Actually, it's just the same as「miss*pelling」but more simple to type. The regex「ss*」means“an‘s’, followed by zero or more‘s’”, while「s+」means“one or more‘s’”. Both really the same.</p>
<p>The special character‘|’means“or”. Unlike‘+’,‘*’, and‘?’which act on the thing <i>immediately</i> before, the‘|’is more“global”. </p>
<pre>    give me (this|that) one</pre><p>Would match lines that had“give me this one”or“give me that one”in them.</p><p>You can even combine more than two:</p>
<pre>    give me (this|that|the other) one</pre>
<p>How about:</p>
<pre>    [Ii]t is a (nice |sunny |bright |clear )*day</pre>
<p>Here, the“whatever”immediately before the‘*’is</p>
<pre>    (nice |sunny |bright |clear )</pre><p>So this regex would match all the following lines:</p><pre>   <i>It is a day</i>.
   I think <i>it is a nice day</i>.
   <i>It is a clear sunny day</i> today.
   If <i>it is a clear sunny nice sunny sunny sunny bright day</i> then....</pre><p>Notice how the「[Ii]t」matches either“It”or“it”?</p><p>Note that the above regex would also match</p>
<pre>   fru<i>it is a day</i></pre><p>because it indeed fulfills all requirements of the regex, even though the“it”is really part of the word“fruit”. To answer concerns like this, which are common, are‘&lt;’and‘&gt;’, which mean“word break”. The regex「&lt;it」would match any line with“it”<i>beginning a word</i>, while「it&gt;」would match any line with“it”<i>ending a word</i>. And, of course,「&lt;it&gt;」would match any line with <i>the word</i>“it”in it.</p><p>Going back to the regex to find grey/gray, that would make more sense, then, as</p>
<pre>    &lt;gr[ae]y&gt;</pre><p>which would match only the <i>words</i>“grey”and“gray”. Somewhat similar are‘^’and‘$’, which mean“beginning of line”and“end of line”, respectively (but, not in a character class, of course). So the regex「^fun」would find any line that begins with the letters“fun”, while「^fun&gt;」would find any line that begins with the <i>word</i>“fun”. 「^fun$」would find any line that was exactly“fun”.</p><p>Finally,「^\s*fun\s*$」would match any line that“fun”exactly, but perhaps also had leading and/or trailing whitespace.</p>
<p>That's pretty much it. There are more complex things, some of which I'll mention in the list below, but even with these few simple constructs one can specify very detailed and complex patterns.</p>
<p>Let's summarize some of the special things in regular expressions:</p>
<pre>Items that are basic units:
  <i>char</i>      any non-special character matches itself.
  \<i>char</i>     special chars, when proceeded by \, become non-special.
  .         Matches any one character (except \n).
  \n        Newline
  \t        Tab.
  \r        Carriage Return.
  \f        Formfeed.
  \d        Digit. Just a short-hand for [0-9].
  \w        Word element. Just a short-hand for [0-9a-zA-Z_].
  \s        Whitespace. Just a short-hand for [\t \n\r\f].
  \## \###  Two or three digit octal number indicating a single byte.
  [<i>chars</i>]   Matches a character if it's one of the characters listed.
  [^<i>chars</i>]  Matches a character if it's not one of the ones listed.
  The \<i>char</i> items above can be used within a character class,
  but not the items below.
  \D        Anything not \d.
  \W        Anything not \w.
  \S        Anything not \s.
  \a        Any ASCII character.
  \A        Any multibyte character.
  \k        Any (not half-width) katakana character (including ー).
  \K        Any character not \k (except \n).
  \h        Any hiragana character.
  \H        Any character not \h (except \n).
  (<i>regex</i>)   Parens make the <i>regex</i> one unit.
  (?:<i>regex</i>)   [from perl5] Grouping-only parens -- can't use for \# (below)
  \c        Any JISX0208 kanji (kuten rows 16-84)
  \C        Any character not \c (except \n).
  \#        Match whatever was matched by the #th paren from the left.
With“☆”to indicate one“unit”as above, the following may be used:
  ☆?       A ☆ allowed, but not required.
  ☆+       At least one ☆ required, but more ok.
  ☆*       Any number of ☆ ok, but none required.
There are also ways to match“situations”:
  \b        A word boundary.
  &lt;         Same as \b.
  &gt;         Same as \b.
  ^         Matches the beginning of the line.
  $         Matches the end of the line.
Finally, the“or”is
  <i>reg1</i>|<i>reg2</i> Match if either <i>reg1</i> or <i>reg2</i> match.
Note that“\k”and the like aren't allowed in character classes, so
something such as「[\k\h]」to try to get all kana won't work.
Use 「(\k|\h)」instead.
</pre> <h2>BUGS</h2>
<p>Needs full support for half-width katakana and JIS X 0212-1990. <br/> Non-EUC (JIS &amp; SJIS) items not tested well. <br/> Probably won't work on non-UNIX systems. <br/> Screen control codes (for clear and highlight commands) are hard-coded for ANSI/VT100/kterm.</p> <h2>AUTHOR</h2>
<p>Jeffrey Friedl (jfriedl@nff.ncl.omron.co.jp)</p> <h2>INFO</h2>
<p>Jim Breen's text files <i>edict</i> and <i>kanjidic</i> and their documentation can be found in“pub/nihongo”on ftp.cc.monash.edu.au (130.194.1.106</p>
<p>Information on input and output encoding and codes can be found in Ken Lunde's <i>Understanding Japanese Information Processing</i> (日本語情報処理) published by O'Reilly and Associates. ISBN 1-56592-043-0. There is also a Japanese edition published by SoftBank.</p>
<p>A program to convert files among the various encoding methods is Dr. Ken Lunde's<i>jconv</i>, which can also be found on ftp.cc.monash.edu.au. <i>Jconv</i> is also useful for converting halfwidth katakana (which <i>lookup</i> doesn't yet support well) to full-width.</p>
