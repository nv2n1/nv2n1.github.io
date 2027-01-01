---
title: "Mail::SpamAssassin::Plugin::Shortcircuit(3)"
name: "mail-spamassassin-plugin-shortcircuit"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin-shortcircuit/"
description: "Mail::SpamAssassin::Plugin::Shortcircuit – short-circuit evaluation for certain rules"
---

<p>Mail::SpamAssassin::Plugin::Shortcircuit – short-circuit evaluation for certain rules</p> <h2>SYNOPSIS</h2>
<pre><code>  loadplugin     Mail::SpamAssassin::Plugin::Shortcircuit
  report Content analysis details:   (_SCORE_ points, _REQD_ required, s/c _SCTYPE_)
  add_header all Status "_YESNO_, score=_SCORE_ required=_REQD_ tests=_TESTS_ shortcircuit=_SCTYPE_ autolearn=_AUTOLEARN_ version=_VERSION_"</code></pre><h2>DESCRIPTION</h2>
<p>This plugin implements simple, test-based shortcircuiting. Shortcircuiting a test will force all other pending rules to be skipped, if that test is hit. In addition, a symbolic rule, &quot;SHORTCIRCUIT&quot;, will fire.</p>
<p>Recommended usage is to use &quot;priority&quot; to set rules with strong S/O values (ie. 1.0) to be run first, and make instant spam or ham classification based on that.</p> <h2>CONFIGURATION SETTINGS</h2>
<p>The following configuration settings are used to control shortcircuiting:</p>
<dl> 
<dt>shortcircuit SYMBOLIC_TEST_NAME {ham|spam|on|off}</dt> 
<dd>Shortcircuiting a test will force all other pending rules to be skipped, if that test is hit. <p>Recommended usage is to use &quot;priority&quot; to set rules with strong S/O values (ie. 1.0) to be run first, and make instant spam or ham classification based on that.</p> <p>To override a test that uses shortcircuiting, you can set the classification type to &quot;off&quot;.</p> <p>Note that DNS and other network lookups are launched when SA reaches priority -100. If you want to shortcircuit scanning before any network queries are sent, you need to set lower than -100 priority to any such rule, like -200 as in the examples below.</p> <p>Shortcircuited test will be automatically set to priority -200, but only if the original priority is unchanged at default 0.</p> </dd>
</dl> <dl> 
<dt>on</dt> 
<dd>Shortcircuits the rest of the tests, but does not make a strict classification of spam or ham. Rather, it uses the default score for the rule being shortcircuited. This would allow you, for example, to define a rule such as  <pre>  body TEST /test/
  describe TEST test rule that scores barely over spam threshold
  score TEST 5.5
  priority TEST -200
  shortcircuit TEST on
    </pre> <p>The result of a message hitting the above rule would be a final score of 5.5, as opposed to 100 (default) if it were classified as spam.</p> </dd> 
<dt>off</dt> 
<dd>Disables shortcircuiting on said rule.</dd> 
<dt>spam</dt> 
<dd>Shortcircuit the rule using a set of defaults; override the default score of this rule with the score from &quot;shortcircuit_spam_score&quot;, set the &quot;noautolearn&quot; tflag, and set priority to -200. In other words, equivalent to:  <pre>  shortcircuit TEST on
  priority TEST -200
  score TEST 100
  tflags TEST noautolearn
    </pre> </dd> 
<dt>ham</dt> 
<dd>Shortcircuit the rule using a set of defaults; override the default score of this rule with the score from &quot;shortcircuit_ham_score&quot;, set the &quot;noautolearn&quot; and &quot;nice&quot; tflags, and set priority to -200. In other words, equivalent to:  <pre>  shortcircuit TEST on
  priority TEST -200
  score TEST -100
  tflags TEST noautolearn nice
    </pre> </dd>
</dl> 
<dl> 
<dt>shortcircuit_spam_score n.nn (default: 100)</dt> 
<dd>When shortcircuit is used on a rule, and the shortcircuit classification type is set to &quot;spam&quot;, this value should be applied in place of the default score for that rule.</dd> 
<dt>shortcircuit_ham_score n.nn (default: -100)</dt> 
<dd>When shortcircuit is used on a rule, and the shortcircuit classification type is set to &quot;ham&quot;, this value should be applied in place of the default score for that rule.</dd> 
<dt>shortcircuit_min_ham_score n.nn (default: undef)</dt> 
<dd>When shortcircuit_min_ham_score is set, SpamAssassin will stop processing when total score will be lower then this value.</dd> 
<dt>shortcircuit_max_spam_score n.nn (default: undef)</dt> 
<dd>When shortcircuit_max_spam_score is set, SpamAssassin will stop processing when total score will be higher then this value.</dd>
</dl> <h2>TAGS</h2>
<p>The following tags are added to the set available for use in reports, headers etc.:</p>

<pre>  _SC_              shortcircuit status (classification and rule name)
  _SCRULE_          rulename that caused the shortcircuit 
  _SCTYPE_          shortcircuit classification (&quot;spam&quot;, &quot;ham&quot;, &quot;default&quot;, &quot;none&quot;)
</pre> <h2>SEE ALSO</h2>
<p>&quot;https://bz.apache.org/SpamAssassin/show_bug.cgi?id=3109&quot;</p>
