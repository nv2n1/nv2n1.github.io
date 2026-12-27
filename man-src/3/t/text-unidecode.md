---
title: "Text::Unidecode(3)"
name: "text-unidecode"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-unidecode/"
description: "Text::Unidecode – plain ASCII transliterations of Unicode text"
---

<p>Text::Unidecode -- plain ASCII transliterations of Unicode text</p> <h2>SYNOPSIS</h2>
<pre><code>  use utf8;
  use Text::Unidecode;
  print unidecode(
    "北亰\n"
    # Chinese characters for Beijing (U+5317 U+4EB0)
  );
  
  # That prints: Bei Jing</code></pre><h2>DESCRIPTION</h2>
<p>It often happens that you have non-Roman text data in Unicode, but you can't display it-- usually because you're trying to show it to a user via an application that doesn't support Unicode, or because the fonts you need aren't accessible. You could represent the Unicode characters as &quot;???????&quot; or &quot;\15BA\15A0\1610...&quot;, but that's nearly useless to the user who actually wants to read what the text says.</p>
<p>What Text::Unidecode provides is a function, &quot;unidecode(...)&quot; that takes Unicode data and tries to represent it in US-ASCII characters (i.e., the universally displayable characters between 0x00 and 0x7F). The representation is almost always an attempt at <i>transliteration</i>-- i.e., conveying, in Roman letters, the pronunciation expressed by the text in some other writing system. (See the example in the synopsis.)</p>
<p>NOTE:</p>
<p>To make sure your perldoc/Pod viewing setup for viewing this page is working: The six-letter word &quot;résumé&quot; should look like &quot;resume&quot; with an &quot;/&quot; accent on each &quot;e&quot;.</p>
<p>For further tests, and help if that doesn't work, see below, &quot;A POD ENCODING TEST&quot;.</p> <h2>DESIGN PHILOSOPHY</h2>
<p>Unidecode's ability to transliterate from a given language is limited by two factors:</p>
<ul> <li>The amount and quality of data in the written form of the original language <p>So if you have Hebrew data that has no vowel points in it, then Unidecode cannot guess what vowels should appear in a pronunciation. S f y hv n vwls n th npt, y wn't gt ny vwls n th tpt. (This is a specific application of the general principle of &quot;Garbage In, Garbage Out&quot;.)</p> </li> <li>Basic limitations in the Unidecode design <p>Writing a real and clever transliteration algorithm for any single language usually requires a lot of time, and at least a passable knowledge of the language involved. But Unicode text can convey more languages than I could possibly learn (much less create a transliterator for) in the entire rest of my lifetime. So I put a cap on how intelligent Unidecode could be, by insisting that it support only context-<i>in</i>sensitive transliteration. That means missing the finer details of any given writing system, while still hopefully being useful.</p> </li>
</ul>
<p>Unidecode, in other words, is quick and dirty. Sometimes the output is not so dirty at all: Russian and Greek seem to work passably; and while Thaana (Divehi, AKA Maldivian) is a definitely non-Western writing system, setting up a mapping from it to Roman letters seems to work pretty well. But sometimes the output is <i>very</i> <i>dirty:</i> Unidecode does quite badly on Japanese and Thai.</p>
<p>If you want a smarter transliteration for a particular language than Unidecode provides, then you should look for (or write) a transliteration algorithm specific to that language, and apply it instead of (or at least before) applying Unidecode.</p>
<p>In other words, Unidecode's approach is broad (knowing about dozens of writing systems), but shallow (not being meticulous about any of them).</p> <h2>FUNCTIONS</h2>
<p>Text::Unidecode provides one function, &quot;unidecode(...)&quot;, which is exported by default. It can be used in a variety of calling contexts:</p>
<dl> 
<dt>&quot;$out = unidecode( $in );&quot; # scalar context</dt> 
<dd>This returns a copy of $in, transliterated.</dd> 
<dt>&quot;$out = unidecode( @in );&quot; # scalar context</dt> 
<dd>This is the same as &quot;$out = unidecode(join &quot;&quot;, @in);&quot;</dd> 
<dt>&quot;@out = unidecode( @in );&quot; # list context</dt> 
<dd>This returns a list consisting of copies of @in, each transliterated. This is the same as &quot;@out = map scalar(unidecode($_)), @in;&quot;</dd> 
<dt>&quot;unidecode( @items );&quot; # void context</dt> 
 
<dt>&quot;unidecode( @bar, $foo, @baz );&quot; # void context</dt> 
<dd>Each item on input is replaced with its transliteration. This is the same as &quot;for(@bar, $foo, @baz) { $_ = unidecode($_) }&quot;</dd>
</dl>
<p>You should make a minimum of assumptions about the output of &quot;unidecode(...)&quot;. For example, if you assume an all-alphabetic (Unicode) string passed to &quot;unidecode(...)&quot; will return an all-alphabetic string, you're wrong-- some alphabetic Unicode characters are transliterated as strings containing punctuation (e.g., the Armenian letter &quot;Թ&quot; (U+0539), currently transliterates as &quot;T`&quot; (capital-T then a backtick).</p>
<p>However, these are the assumptions you <i>can</i> make:</p>
<ul> <li>Each character 0x0000 - 0x007F transliterates as itself. That is, &quot;unidecode(...)&quot; is 7-bit pure.</li> <li>The output of &quot;unidecode(...)&quot; always consists entirely of US-ASCII characters-- i.e., characters 0x0000 - 0x007F.</li> <li>All Unicode characters translate to a sequence of (any number of) characters that are newline (&quot;\n&quot;) or in the range 0x0020-0x007E. That is, no Unicode character translates to &quot;\x01&quot;, for example. (Although if you have a &quot;\x01&quot; on input, you'll get a &quot;\x01&quot; in output.)</li> <li>Yes, some transliterations produce a &quot;\n&quot; but it's just a few, and only with good reason. Note that the value of newline (&quot;\n&quot;) varies from platform to platform-- see perlport.</li> <li>Some Unicode characters may transliterate to nothing (i.e., empty string).</li> <li>Very many Unicode characters transliterate to multi-character sequences. E.g., Unihan character U+5317, &quot;北&quot;, transliterates as the four-character string &quot;Bei &quot;.</li> <li>Within these constraints, <i>I may change</i> the transliteration of characters in future versions. For example, if someone convinces me that that the Armenian letter &quot;Թ&quot;, currently transliterated as &quot;T`&quot;, would be better transliterated as &quot;D&quot;, I <i>may</i> well make that change.</li> <li>Unfortunately, there are many characters that Unidecode doesn't know a transliteration for. This is generally because the character has been added since I last revised the Unidecode data tables. I'm <i>always</i> catching up!</li>
</ul> <h2>DESIGN GOALS AND CONSTRAINTS</h2>
<p>Text::Unidecode is meant to be a transliterator of last resort, to be used once you've decided that you can't just display the Unicode data as is, <i>and once you've decided you don't have a</i> <i>more clever, language-specific transliterator available,</i> or once you've <i>already applied</i> smarter algorithms or mappings that you prefer and you now just want Unidecode to do cleanup.</p>
<p>Unidecode transliterates context-insensitively-- that is, a given character is replaced with the same US-ASCII (7-bit ASCII) character or characters, no matter what the surrounding characters are.</p>
<p>The main reason I'm making Text::Unidecode work with only context-insensitive substitution is that it's fast, dumb, and straightforward enough to be feasible. It doesn't tax my (quite limited) knowledge of world languages. It doesn't require me writing a hundred lines of code to get the Thai syllabification right (and never knowing whether I've gotten it wrong, because I don't know Thai), or spending a year trying to get Text::Unidecode to use the ChaSen algorithm for Japanese, or trying to write heuristics for telling the difference between Japanese, Chinese, or Korean, so it knows how to transliterate any given Uni-Han glyph. And moreover, context-insensitive substitution is still mostly useful, but still clearly couldn't be mistaken for authoritative.</p>
<p>Text::Unidecode is an example of the 80/20 rule in action-- you get 80% of the usefulness using just 20% of a &quot;real&quot; solution.</p>
<p>A &quot;real&quot; approach to transliteration for any given language can involve such increasingly tricky contextual factors as these:</p>
<dl> 
<dt>The previous / preceding character(s)</dt> 
<dd>What a given symbol &quot;X&quot; means, could depend on whether it's followed by a consonant, or by vowel, or by some diacritic character.</dd> 
<dt>Syllables</dt> 
<dd>A character &quot;X&quot; at end of a syllable could mean something different from when it's at the start-- which is especially problematic when the language involved doesn't explicitly mark where one syllable stops and the next starts.</dd> 
<dt>Parts of speech</dt> 
<dd>What &quot;X&quot; sounds like at the end of a word, depends on whether that word is a noun, or a verb, or what.</dd> 
<dt>Meaning</dt> 
<dd>By semantic context, you can tell that this ideogram &quot;X&quot; means &quot;shoe&quot; (pronounced one way) and not &quot;time&quot; (pronounced another), and that's how you know to transliterate it one way instead of the other.</dd> 
<dt>Origin of the word</dt> 
<dd>&quot;X&quot; means one thing in loanwords and/or placenames (and derivatives thereof), and another in native words.</dd> 
<dt>&quot;It's just that way&quot;</dt> 
<dd>&quot;X&quot; normally makes the /X/ sound, except for this list of seventy exceptions (and words based on them, sometimes indirectly). Or: you never can tell which of the three ways to pronounce &quot;X&quot; this word actually uses; you just have to know which it is, so keep a dictionary on hand!</dd> 
<dt>Language</dt> 
<dd>The character &quot;X&quot; is actually used in several different languages, and you have to figure out which you're looking at before you can determine how to transliterate it.</dd>
</dl>
<p>Out of a desire to avoid being mired in <i>any</i> of these kinds of contextual factors, I chose to exclude <i>all of them</i> and just stick with context-insensitive replacement.</p> <h2>A POD ENCODING TEST</h2>
<ul> <li>&quot;Brontë&quot; is six characters that should look like &quot;Bronte&quot;, but with double-dots on the &quot;e&quot; character.</li> <li>&quot;Résumé&quot; is six characters that should look like &quot;Resume&quot;, but with /-shaped accents on the &quot;e&quot; characters.</li> <li>&quot;læti&quot; should be <i>four</i> letters long-- the second letter should not be two letters &quot;ae&quot;, but should be a single letter that looks like an &quot;a&quot; entirely fused with an &quot;e&quot;.</li> <li>&quot;χρονος&quot; is six Greek characters that should look kind of like: xpovoc</li> <li>&quot;КАК ВАС ЗОВУТ&quot; is three short Russian words that should look a lot like: KAK BAC 3OBYT</li> <li>&quot;ടധ&quot; is two Malayalam characters that should look like: sw</li> <li>&quot;丫二十一&quot; is four Chinese characters that should look like: &quot;Y=+-&quot;</li> <li>&quot;Ｈｅｌｌｏ&quot; is five characters that should look like: Hello</li>
</ul>
<p>If all of those come out right, your Pod viewing setup is working fine-- welcome to the 2010s! If those are full of garbage characters, consider viewing this page as HTML at &lt;https://metacpan.org/pod/Text::Unidecode&gt; or &lt;http://search.cpan.org/perldoc?Text::Unidecode&gt;</p>
<p>If things look mostly okay, but the Malayalam and/or the Chinese are just question-marks or empty boxes, it's probably just that your computer lacks the fonts for those.</p> <h2>TODO</h2>
<p>Lots:</p>
<p>* Rebuild the Unihan database. (Talk about hitting a moving target!)</p>
<p>* Add tone-numbers for Mandarin hanzi? Namely: In Unihan, when tone marks are present (like in &quot;kMandarin: dào&quot;, should I continue to transliterate as just &quot;Dao&quot;, or should I put in the tone number: &quot;Dao4&quot;? It would be pretty jarring to have digits appear where previously there was just alphabetic stuff-- But tone numbers make Chinese more readable. (I have a clever idea about doing this, for Unidecode v2 or v3.)</p>
<p>* Start dealing with characters over U+FFFF. Cuneiform! Emojis! Whatever!</p>
<p>* Fill in all the little characters that have crept into the Misc Symbols Etc blocks.</p>
<p>* More things that need tending to are detailed in the TODO.txt file, included in this distribution. Normal installs probably don't leave the TODO.txt lying around, but if nothing else, you can see it at &lt;http://search.cpan.org/search?dist=Text::Unidecode&gt;</p> <h2>MOTTO</h2>
<p>The Text::Unidecode motto is:</p>

<pre>  It's better than nothing!
</pre>
<p>...in <i>both</i> meanings: 1) seeing the output of &quot;unidecode(...)&quot; is better than just having all font-unavailable Unicode characters replaced with &quot;?&quot;'s, or rendered as gibberish; and 2) it's the worst, i.e., there's nothing that Text::Unidecode's algorithm is better than. All sensible transliteration algorithms (like for German, see below) are going to be smarter than Unidecode's.</p> <h2>WHEN YOU DON'T LIKE WHAT UNIDECODE DOES</h2>
<p>I will repeat the above, because some people miss it:</p>
<p>Text::Unidecode is meant to be a transliterator of <i>last resort,</i> to be used once you've decided that you can't just display the Unicode data as is, <i>and once you've decided you don't have a</i> <i>more clever, language-specific transliterator available</i>-- or once you've <i>already applied</i> a smarter algorithm and now just want Unidecode to do cleanup.</p>
<p>In other words, when you don't like what Unidecode does, <i>do it</i> <i>yourself.</i> Really, that's what the above says. Here's how you would do this for German, for example:</p>
<p>In German, there's the typographical convention that an umlaut (the double-dots on: ä ö ü) can be written as an &quot;-e&quot;, like with &quot;Schön&quot; becoming &quot;Schoen&quot;. But Unidecode doesn't do that-- I have Unidecode simply drop the umlaut accent and give back &quot;Schon&quot;.</p>
<p>(I chose this not because I'm a big meanie, but because <i>generally</i> changing &quot;ü&quot; to &quot;ue&quot; is disastrous for all text that's <i>not in German</i>. Finnish &quot;Hyvää päivää&quot; would turn into &quot;Hyvaeae paeivaeae&quot;. And I discourage you from being <i>yet</i> <i>another</i> German who emails me, trying to impel me to consider a typographical nicety of German to be more important than <i>all other languages</i>.)</p>
<p>If you know that the text you're handling is probably in German, and you want to apply the &quot;umlaut becomes -e&quot; rule, here's how to do it for yourself (and then use Unidecode as <i>the fallback</i> afterwards):</p>

<pre>  use utf8;  # &lt;-- probably necessary.
  our( %German_Characters ) = qw(
   Ä AE   ä ae
   Ö OE   ö oe
   Ü UE   ü ue
   ß ss 
  );
  
  use Text::Unidecode qw(unidecode);
  
  sub german_to_ascii {
    my($german_text) = @_;
    
    $german_text =~
      s/([ÄäÖöÜüß])/$German_Characters{$1}/g;
    
    # And now, as a *fallthrough*:
    $german_text = unidecode( $german_text );
    return $german_text;
  }
</pre>
<p>To pick another example, here's something that's not about a specific language, but simply having a preference that may or may not agree with Unidecode's (i.e., mine). Consider the &quot;¥&quot; symbol. Unidecode changes that to &quot;Y=&quot;. If you want &quot;¥&quot; as &quot;YEN&quot;, then...</p>

<pre>  use Text::Unidecode qw(unidecode);
  sub my_favorite_unidecode {
    my($text) = @_;
    
    $text =~ s/¥/YEN/g;
    
    # ...and anything else you like, such as:
    $text =~ s/€/Euro/g;
    
    # And then, as a fallback,...
    $text = unidecode($text);
     
    return $text;    
  }
</pre>
<p>Then if you do:</p>

<pre>  print my_favorite_unidecode(&quot;You just won ¥250,000 and €40,000!!!&quot;);
</pre>
<p>...you'll get:</p>

<pre>  You just won YEN250,000 and Euro40,000!!!
</pre>
<p>...just as you like it.</p>
<p>(By the way, the reason <i>I</i> don't have Unidecode just turn &quot;¥&quot; into &quot;YEN&quot; is that the same symbol also stands for yuan, the Chinese currency. A &quot;Y=&quot; is nicely, <i>safely</i> neutral as to whether we're talking about yen or yuan-- Japan, or China.)</p>
<p>Another example: for hanzi/kanji/hanja, I have designed Unidecode to transliterate according to the value that that character has in Mandarin (otherwise Cantonese,...). Some users have complained that applying Unidecode to Japanese produces gibberish.</p>
<p>To make a long story short: transliterating from Japanese is <i>difficult</i> and it requires a <i>lot</i> of context-sensitivity. If you have text that you're fairly sure is in Japanese, you're going to have to use a Japanese-specific algorithm to transliterate Japanese into ASCII. (And then you can call Unidecode on the output from that-- it is useful for, for example, turning ｆｕｌｌｗｉｄｔｈ characters into their normal (ASCII) forms.</p>
<p>(Note, as of August 2016: I have titanic but tentative plans for making the value of Unihan characters be something you could set parameters for at runtime, in changing the order of &quot;Mandarin else Cantonese else...&quot; in the value retrieval. Currently that preference list is hardwired on my end, at module-build time. Other options I'm considering allowing for: whether the Mandarin and Cantonese values should have the tone numbers on them; whether every Unihan value should have a terminal space; and maybe other clever stuff I haven't thought of yet.)</p> <h2>CAVEATS</h2>
<p>If you get really implausible nonsense out of &quot;unidecode(...)&quot;, make sure that the input data really is a utf8 string. See perlunicode and perlunitut.</p>
<p><i>Unidecode will work disastrously bad on Japanese.</i> That's because Japanese is very very hard. To extend the Unidecode motto, Unidecode is better than nothing, and with Japanese, <i>just barely!</i></p>
<p>On pure Mandarin, Unidecode will frequently give odd values-- that's because a single hanzi can have several readings, and Unidecode only knows what the Unihan database says is the most common one.</p> <h2>THANKS</h2>
<p>Thanks to (in only the sloppiest of sorta-chronological order): Jordan Lachler, Harald Tveit Alvestrand, Melissa Axelrod, Abhijit Menon-Sen, Mark-Jason Dominus, Joe Johnston, Conrad Heiney, fileformat.info, Philip Newton, 唐鳳, Tomaž Šolc, Mike Doherty, JT Smith and the MadMongers, Arden Ogg, Craig Copris, David Cusimano, Brendan Byrd, Hex Martin, and <i>many</i> other pals who have helped with the ideas or values for Unidecode's transliterations, or whose help has been in the secret F5 tornado that constitutes the internals of Unidecode's implementation.</p>
<p>And thank you to the many people who have encouraged me to plug away at this project. A decade went by before I had any idea that more than about 4 or 5 people were using or getting any value out of Unidecode. I am told that actually my figure was missing some zeroes on the end!</p> <h2>PORTS</h2>
<p>Some wonderful people have ported Unidecode to other languages!</p>
<ul> <li>Python: &lt;https://pypi.python.org/pypi/Unidecode&gt;</li> <li>PHP: &lt;https://github.com/silverstripe-labs/silverstripe-unidecode&gt;</li> <li>Ruby: &lt;http://www.rubydoc.info/gems/unidecode/1.0.0/frames&gt;</li> <li>JavaScript: &lt;https://www.npmjs.org/package/unidecode&gt;</li> <li>Java: &lt;https://github.com/xuender/unidecode&gt;</li>
</ul>
<p>I can't vouch for the details of each port, but these are clever people, so I'm sure they did a fine job.</p> <h2>SEE ALSO</h2>
<p>An article I wrote for <i>The Perl Journal</i> about Unidecode: &lt;http://interglacial.com/tpj/22/&gt; (<b>READ IT!</b>)</p>
<p>Jukka Korpela's &lt;http://www.cs.tut.fi/~jkorpela/fui.html8&gt; which is brilliantly useful, and its code is brilliant (so, view source!). I was <i>kinda</i> thinking about maybe doing something <i>sort of</i> like that for the v2.x versions of Unicode-- but now he's got me convinced that I should go right ahead.</p>
<p>Tom Christiansen's <i>Perl Unicode Cookbook</i>, &lt;http://www.perl.com/pub/2012/04/perlunicook-standard-preamble.html&gt;</p>
<p>Unicode Consortium: &lt;http://www.unicode.org/&gt;</p>
<p>Searchable Unihan database: &lt;http://www.unicode.org/cgi-bin/GetUnihanData.pl&gt;</p>
<p>Geoffrey Sampson. 1990. <i>Writing Systems: A Linguistic Introduction.</i> ISBN: 0804717567</p>
<p>Randall K. Barry (editor). 1997. <i>ALA-LC Romanization Tables:</i> <i>Transliteration Schemes for Non-Roman Scripts.</i> ISBN: 0844409405 [ALA is the American Library Association; LC is the Library of Congress.]</p>
<p>Rupert Snell. 2000. <i>Beginner's Hindi Script (Teach Yourself</i> <i>Books).</i> ISBN: 0658009109</p> <h2>LICENSE</h2>
<p>Copyright (c) 2001, 2014, 2015, 2016 Sean M. Burke.</p>
<p>Unidecode is distributed under the Perl Artistic License ( perlartistic ), namely:</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>DISCLAIMER</h2>
<p>Much of Text::Unidecode's internal data is based on data from The Unicode Consortium, with which I am unaffiliated. A good deal of the internal data comes from suggestions that have been contributed by people other than myself.</p>
<p>The views and conclusions contained in my software and documentation are my own-- they should not be interpreted as representing official policies, either expressed or implied, of The Unicode Consortium; nor should they be interpreted as necessarily the views or conclusions of people who have contributed to this project.</p>
<p>Moreover, I discourage you from inferring that choices that I've made in Unidecode reflect political or linguistic prejudices on my part. Just because Unidecode doesn't do great on your language, or just because it might seem to do better on some another language, please don't think I'm out to get you!</p> <h2>AUTHOR</h2>
<p>Your pal, Sean M. Burke &quot;sburke@cpan.org&quot;</p> <h2>O HAI!</h2>
<p>If you're using Unidecode for anything interesting, be cool and email me, I'm always curious what people use this for. (The answers so far have surprised me!)</p>
