---
title: "Mail::SpamAssassin::Plugin::Bayes(3)"
name: "mail-spamassassin-plugin-bayes"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin-bayes/"
description: "Mail::SpamAssassin::Plugin::Bayes – determine spammishness using a Bayesian classifier"
---

<p>Mail::SpamAssassin::Plugin::Bayes – determine spammishness using a Bayesian classifier</p> <h2>DESCRIPTION</h2>
<p>This is a Bayesian-style probabilistic classifier, using an algorithm based on the one detailed in Paul Graham's <i>A Plan For Spam</i> paper at:</p>

<pre>  http://www.paulgraham.com/spam.html
</pre>
<p>It also incorporates some other aspects taken from Graham Robinson's webpage on the subject at:</p>

<pre>  http://radio.weblogs.com/0101454/stories/2002/09/16/spamDetection.html
</pre>
<p>And the chi-square probability combiner as described here:</p>

<pre>  http://www.linuxjournal.com/print.php?sid=6467
</pre>
<p>The results are incorporated into SpamAssassin as the BAYES_* rules.</p> <h2>USER SETTINGS</h2>
<dl> 
<dt>bayes_stopword_languages lang (default: en)</dt> 
<dd>Languages enabled in bayes stopwords processing, every language have a default stopwords regexp, tokens matching this regular expression will not be considered in bayes processing. <p>Custom regular expressions for additional languages can be defined in &quot;local.cf&quot;.</p> <p>Custom regular expressions can be specified by using the &quot;bayes_stopword_lang&quot; keyword like in the following example:</p>  <pre> bayes_stopword_languages en se
 bayes_stopword_en (?:you|me)
 bayes_stopword_se (?:du|mig)
    </pre> <p>Regexps are case-insensitive will be anchored automatically at beginning and end.</p> <p>To disable stopwords usage, specify &quot;bayes_stopword_languages disable&quot;.</p> <p>Only one bayes_stopword_languages or bayes_stopword_xx configuration line can be used. New configuration line will override the old one, for example the ones from SpamAssassin default ruleset (60_bayes_stopwords.cf).</p> </dd> 
<dt>bayes_max_token_length (default: 15)</dt> 
<dd>Configure the maximum number of character a token could contain</dd>
</dl>
