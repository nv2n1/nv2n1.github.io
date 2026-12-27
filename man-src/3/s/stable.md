---
title: "stable(3)"
name: "stable"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stable/"
description: "stable – Experimental features made easy, once we know they're stable"
---

<p>stable – Experimental features made easy, once we know they're stable</p> <h2>VERSION</h2>
<p>version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>        use stable 'lexical_subs', 'bitwise';
        my sub is_odd($value) { $value &amp; 1 }</code></pre><h2>DESCRIPTION</h2>
<p>The experimental pragma makes it easy to turn on experiments while turning off associated warnings. You should read about it, if you don't already know what it does.</p>
<p>Seeing &quot;use experimental&quot; in code might be scary. In fact, it probably should be! Code that uses experimental features might break in the future if the perl development team decides that the experiment needs to be altered. When experiments become stable, because the developers decide they're a success, the warnings associated with them go away. When that happens, they can generally be turned on with &quot;use feature&quot;.</p>
<p>This is great, if you are using a version of perl where the feature you want is already stable. If you're using an older perl, though, it might be the case that you want to use an experimental feature that still warns, even though there's no risk in using it, because subsequent versions of perl have that feature unchanged and now stable.</p>
<p>Here's an example: The &quot;postderef&quot; feature was added in perl 5.20.0. In perl 5.24.0, it was marked stable. Using it would no longer trigger a warning. The behavior of the feature didn't change between 5.20.0 and 5.24.0. That means that it's perfectly safe to use the feature on 5.20 or 5.22, even though there's a warning.</p>
<p>In that case, you could very justifiably add &quot;use experimental 'postderef'&quot; but the casual reader may still be worried at seeing that. The &quot;stable&quot; pragma exists to turn on experimental features only when it's known that their behavior in the running perl is their stable behavior.</p>
<p>If you try to use an experimental feature that isn't stable or available on the running version of perl, an exception will be thrown. You should also take care that you've required the version of &quot;stable&quot; that you need!</p>
<p>If it's not immediately obvious why, here's a bit of explanation:</p>
<ul> <li>&quot;stable&quot; comes with perl, starting with perl v5.38.</li> <li>Imagine that v5.38 adds a feature called &quot;florps&quot;. It will stop being experimental in v5.42.</li> <li>The version of &quot;stable&quot; that comes with perl v5.38 can't know that the <i>florps</i> experiment will succeed, so you can't &quot;use stable 'florps'&quot; on the version of stable ships with v5.38, because it can't see the future!</li> <li>You'll need to write &quot;use stable 1.234 'florps'&quot; to say that you need version 1.234 of stable, which is when <i>florps</i> became known to stable.</li>
</ul>
<p>Sure, it's a little weird, but it's worth it! The documentation of this pragma will tell you what version of &quot;stable&quot; you need to require in order to use various features. See below.</p>
<p>At present there are only a few &quot;stable&quot; features:</p>
<ul> <li>&quot;bitwise&quot; - stable as of perl 5.22, available via stable 0.031</li> <li>&quot;isa&quot; - stable as of perl 5.32, available via stable 0.031</li> <li>&quot;lexical_subs&quot; - stable as of perl 5.22, available via stable 0.031 <p>Lexical subroutines were actually added in 5.18, and their design did not change, but significant bugs makes them unsafe to use before 5.22.</p> </li> <li>&quot;postderef&quot; - stable as of perl 5.20, available via stable 0.031</li> <li>&quot;const_attr&quot; - stable as of perl 5.22, available via stable 0.032</li> <li>&quot;for_list&quot; - stable as of perl 5.36, available via stable 0.032</li>
</ul> <h2>SEE ALSO</h2>
<p>perlexperiment contains more information about experimental features.</p> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
