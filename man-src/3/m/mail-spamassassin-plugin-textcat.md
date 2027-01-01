---
title: "Mail::SpamAssassin::Plugin::TextCat(3)"
name: "mail-spamassassin-plugin-textcat"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin-textcat/"
description: "Mail::SpamAssassin::Plugin::TextCat – TextCat language guesser"
---

<p>Mail::SpamAssassin::Plugin::TextCat – TextCat language guesser</p> <h2>SYNOPSIS</h2>
<pre><code>  loadplugin     Mail::SpamAssassin::Plugin::TextCat</code></pre><h2>DESCRIPTION</h2>
<p>This plugin will try to guess the language used in the message body text.</p>
<p>You can use the &quot;ok_languages&quot; directive to set which languages are considered okay for incoming mail and if the guessed language is not okay, &quot;UNWANTED_LANGUAGE_BODY&quot; is triggered. Alternatively you can use the X-Languages metadata header directly in rules.</p>
<p>It will always add the results to a &quot;X-Languages&quot; name-value pair in the message metadata data structure. This may be useful as Bayes tokens and can also be used in rules for scoring. The results can also be added to marked-up messages using &quot;add_header&quot;, with the _LANGUAGES_ tag. See Mail::SpamAssassin::Conf for details.</p>
<p>Note: the language cannot always be recognized with sufficient confidence. In that case, no action is taken.</p>
<p>You can use _TEXTCATRESULTS_ tag to view the internal ngram-scoring, it might help fine-tuning settings.</p>
<p>Examples of using X-Languages header directly in rules:</p>

<pre> header OK_LANGS X-Languages =~ /\ben\b/
 score OK_LANGS -1
 header BAD_LANGS X-Languages =~ /\b(?:ja|zh)\b/
 score BAD_LANGS 1
</pre> <h2>USER SETTINGS</h2>
<dl> 
<dt>ok_languages xx [ yy zz ... ]		(default: all)</dt> 
<dd>This option is used to specify which languages are considered okay for incoming mail. SpamAssassin will try to detect the language used in the message body text. <p>Note that the language cannot always be recognized with sufficient confidence. In that case, no action is taken.</p> <p>The rule &quot;UNWANTED_LANGUAGE_BODY&quot; is triggered if none of the languages detected are in the &quot;ok&quot; list. Note that this is the only effect of the &quot;ok&quot; list. It does not act as a welcomelist against any other form of spam scanning.</p> <p>In your configuration, you must use the two or three letter language specifier in lowercase, not the English name for the language. You may also specify &quot;all&quot; if a desired language is not listed, or if you want to allow any language. The default setting is &quot;all&quot;.</p> <p>Examples:</p>  <pre>  ok_languages all         (allow all languages)
  ok_languages en          (only allow English)
  ok_languages en ja zh    (allow English, Japanese, and Chinese)
    </pre> <p>Note: if there are multiple ok_languages lines, only the last one is used.</p> <p>Select the languages to allow from the list below:</p> </dd>
</dl> <dl> 
<dt>af	- Afrikaans</dt> 
 
<dt>am	- Amharic</dt> 
 
<dt>ar	- Arabic</dt> 
 
<dt>be	- Byelorussian</dt> 
 
<dt>bg	- Bulgarian</dt> 
 
<dt>bs	- Bosnian</dt> 
 
<dt>ca	- Catalan</dt> 
 
<dt>cs	- Czech</dt> 
 
<dt>cy	- Welsh</dt> 
 
<dt>da	- Danish</dt> 
 
<dt>de	- German</dt> 
 
<dt>el	- Greek</dt> 
 
<dt>en	- English</dt> 
 
<dt>eo	- Esperanto</dt> 
 
<dt>es	- Spanish</dt> 
 
<dt>et	- Estonian</dt> 
 
<dt>eu	- Basque</dt> 
 
<dt>fa	- Persian</dt> 
 
<dt>fi	- Finnish</dt> 
 
<dt>fr	- French</dt> 
 
<dt>fy	- Frisian</dt> 
 
<dt>ga	- Irish Gaelic</dt> 
 
<dt>gd	- Scottish Gaelic</dt> 
 
<dt>he	- Hebrew</dt> 
 
<dt>hi	- Hindi</dt> 
 
<dt>hr	- Croatian</dt> 
 
<dt>hu	- Hungarian</dt> 
 
<dt>hy	- Armenian</dt> 
 
<dt>id	- Indonesian</dt> 
 
<dt>is	- Icelandic</dt> 
 
<dt>it	- Italian</dt> 
 
<dt>ja	- Japanese</dt> 
 
<dt>ka	- Georgian</dt> 
 
<dt>ko	- Korean</dt> 
 
<dt>la	- Latin</dt> 
 
<dt>lt	- Lithuanian</dt> 
 
<dt>lv	- Latvian</dt> 
 
<dt>mr	- Marathi</dt> 
 
<dt>ms	- Malay</dt> 
 
<dt>ne	- Nepali</dt> 
 
<dt>nl	- Dutch</dt> 
 
<dt>no	- Norwegian</dt> 
 
<dt>pl	- Polish</dt> 
 
<dt>pt	- Portuguese</dt> 
 
<dt>qu	- Quechua</dt> 
 
<dt>rm	- Rhaeto-Romance</dt> 
 
<dt>ro	- Romanian</dt> 
 
<dt>ru	- Russian</dt> 
 
<dt>sa	- Sanskrit</dt> 
 
<dt>sco	- Scots</dt> 
 
<dt>sk	- Slovak</dt> 
 
<dt>sl	- Slovenian</dt> 
 
<dt>sq	- Albanian</dt> 
 
<dt>sr	- Serbian</dt> 
 
<dt>sv	- Swedish</dt> 
 
<dt>sw	- Swahili</dt> 
 
<dt>ta	- Tamil</dt> 
 
<dt>th	- Thai</dt> 
 
<dt>tl	- Tagalog</dt> 
 
<dt>tr	- Turkish</dt> 
 
<dt>uk	- Ukrainian</dt> 
 
<dt>vi	- Vietnamese</dt> 
 
<dt>yi	- Yiddish</dt> 
 
<dt>zh	- Chinese (both Traditional and Simplified)</dt> 
 
<dt>zh.big5	- Chinese (Traditional only)</dt> 
 
<dt>zh.gb2312	- Chinese (Simplified only)</dt> 

</dl> 
 <dl> 
<dt>inactive_languages xx [ yy zz ... ]		(default: see below)</dt> 
<dd>This option is used to specify which languages will not be considered when trying to guess the language. For performance reasons, supported languages that have fewer than about 5 million speakers are disabled by default. Note that listing a language in &quot;ok_languages&quot; automatically enables it for that user. <p>The default setting is:</p> </dd>
</dl> <dl> 
<dt>bs cy eo et eu fy ga gd is la lt lv rm sa sco sl yi</dt> 

</dl> <p>That list is Bosnian, Welsh, Esperanto, Estonian, Basque, Frisian, Irish Gaelic, Scottish Gaelic, Icelandic, Latin, Lithuanian, Latvian, Rhaeto-Romance, Sanskrit, Scots, Slovenian, and Yiddish.</p> <dl> 
<dt>textcat_max_languages N (default: 3)</dt> 
<dd>The maximum number of languages any one message can simultaneously match before its classification is considered unknown. You can try reducing this to 2 or possibly even 1 for more confident results, as it's unusual for a message to contain multiple languages. <p>Read description for textcat_acceptable_score also, as these settings are closely related. Scoring affects how many languages might be matched and here we set the &quot;false positive limit&quot; where we think the engine can't decide what languages message really contain.</p> </dd> 
<dt>textcat_optimal_ngrams N (default: 0)</dt> 
<dd>If the number of ngrams is lower than this number then they will be removed. This can be used to speed up the program for longer inputs. For shorter inputs, this should be set to 0.</dd> 
<dt>textcat_max_ngrams N (default: 400)</dt> 
<dd>The maximum number of ngrams that should be compared with each of the languages models (note that each of those models is used completely).</dd> 
<dt>textcat_acceptable_score N (default: 1.02)</dt> 
<dd>Include any language that scores at least &quot;textcat_acceptable_score&quot; in the returned list of languages. <p>This setting is basically a percentile range. Any language having internal ngram-score within N-percent of the best score is included into results. Larger values than 1.05 are not recommended as it can generate many false matches. A setting of 1.00 would mean a single best scoring language is always forcibly selected, but this is not recommended as then textcat_max_languages can't do its job classifying language as uncertain.</p> <p>Read the description for textcat_max_languages, as these are settings are closely related.</p> <p>You can use _TEXTCATRESULTS_ tag to view the internal ngram-scoring, it might help fine-tuning settings.</p> </dd>
</dl>
