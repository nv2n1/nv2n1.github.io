---
title: "worldwidescience(1)"
name: "worldwidescience"
section: "1"
letter: "w"
url: "/docs/linux/man/1-worldwidescience/"
description: "elvi – surfraw(1) search tools"
---

<p>elvi – surfraw(1) search tools</p>
 <h2>SYNOPSIS</h2>
<pre><code>surfraw elviname [options] search words ...
sr elviname [options] search words ...
sr elviname -help
sr -elvi</code></pre><h2>DESCRIPTION</h2>
<p>This is the man page for the elvi, a set of search tools that form part of <b>surfraw(1)</b>.</p>
<p>Surfraw provides a fast unix command line interface to a variety of popular WWW search engines and other artifacts of power. It reclaims google, altavista, dejanews, freshmeat, research index, slashdot and many others from the false‐prophet, pox‐infested heathen lands of html‐forms, placing these wonders where they belong, deep in unix heartland, as god loving extensions to the shell.</p>
<p>To search using this elvis, do:</p>
<p> <br/> sr elvisname [options] search terms.</p>
<p>For example, to search google for information on Debian ports, using the &quot;I'm feeling lucky&quot; option:</p>
<p> <br/> sr google -l debian ports</p>
<p>To find out about options specific to this elvis, do:</p>
<p> <br/> sr elvisname -local-help</p>
<p>To find out about surfraw, see the man page for surfraw(1). To see the full list of elvi, do:</p>
<p> <br/> sr -elvi</p>
 <h3>Adding the elvi to your path</h3>
<p>If you are a regular user of surfraw, you will probably get sick of typing sr or surfraw each time. You can regain the old behaviour of running the elvi directly by adding the elvi directory (/usr/lib/surfraw) to your path, either manually or using <b>surfraw-update-path(1)</b>.</p>
 <h2>OPTIONS</h2>
<p>Use	<b>sr elviname -local-help</b> for elvi‐specific options.</p>
<p>The following options work with all elvi.</p>

<dl> 
<dt><b>-help</b></dt> 
<dd>Show summary of options (including elvi‐specific options).  </dd> 
<dt><b>-local-help</b></dt> 
<dd>Show elvi‐specific options.  </dd> 
<dt><b>-version</b></dt> 
<dd>Show version of program.  </dd> 
<dt><b>-browser=</b><i>EXECUTABLE</i></dt> 
<dd>Set browser (default: sensible-browser).  </dd> 
<dt><b>-elvi</b></dt> 
<dd>Display a list of other Surfraw mechanisms for conquering evil.  </dd> 
<dt><b>-escape-url-args=yes|no</b></dt> 
<dd>Apply url escaping to arguments (default: yes)  </dd> 
<dt><b>-q|-quote</b></dt> 
<dd>Bracket arguments with &quot; characters (default: no) Note that putting quotes round arguments works now, so you can do, for example: <p> <br/> sr google foo &quot;bar baz&quot; bam</p> <p>and the quoting is passed on to the search engine</p>  </dd>
</dl> <h2>EXAMPLES</h2><p> $ sr ask why is jeeves gay? <br/> $ surfraw google -results=100 RMS, GNU, which is sinner, which is sin? <br/> $ sr austlii -method=phrase dog like <br/> $ /usr/lib/surfraw/rhyme -method=perfect Julian</p>
 <h2>BUGS</h2>
<p>Please report any bugs found (or any web sites in need of surfrawizing) either via the debian bug tracking system (http://bugs.debian.org/) or to the surfraw-devel list (surfraw-devel@lists.alioth.debian.org).</p>
 <h2>SEE ALSO</h2>
<p>http://alioth.debian.org/projects/surfraw/</p>
 <h2>PROPAGANDA</h2><p>Oh Baybe <br/> I need some <br/> Deep Linking <br/> Let us go <br/> Surfin' in the raw! <br/> <br/>
</p>
<p>Read HACKING. Surfrawize the soul of your favourite internet wonder. Join the <b>S</b>hell <b>U</b>sers' <b>R</b>evolutionary <b>Fr</b>ont <b>A</b>gainst the WW<b>W</b> by submitting code. Reclaim heathen lands. Bear witness to the truth. Its love will set you free.</p>
<p>Join us on surfraw-devel@lists.alioth.debian.org</p>
 <h2>AUTHORS</h2>
<p>Originally written by Julian Assange.</p>
<p>Now maintained by the surfraw-devel team &lt;surfraw-devel@lists.alioth.debian.org&gt;.</p>
<p>See the file AUTHORS for the full list of contributors.</p>
<p>Man page by Ian Beckwith, based on the original README and an earlier man page for surfraw(1) by Christian Surchi.</p>
 <h2>COPYRIGHT</h2><p> Copyright (c) 2003‐2018 The Surfraw-Devel Team <br/> &lt;surfraw-devel@lists.alioth.debian.org&gt; <br/> Copyright (c) 2000‐2001 Julian Assange &lt;proff@iq.org&gt; <br/> Copyright (c) 2001 Australian Institute for Collaborative Research <br/> Copyright (c) 2000 Melbourne Institute for Advanced Study</p>
<p>The copyright holders listed above assert no rights on this release of the software ``surfraw'' and thereby explicity place this release into the into the public domain. Do what you will.</p>
