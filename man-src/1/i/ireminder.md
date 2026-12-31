---

title: "ireminder(1)"
name: "ireminder"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ireminder/"
description: "ireminder – Prayer time reminder"
---

<p>ireminder – Prayer time reminder</p> <h2>SYNOPSIS</h2>
<pre><code>ireminder [-ipraytime path] [-skip event_name] [-reminder minutes] [-inplace] [-execr cmd] [-execs cmd] [-help]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ireminder</b> script is written in perl and is meant to be a simplistic wrapper to call and process the 'ipraytime' application. <b>ireminder</b> is used to remind the user via audio indicators of an impending Islamic prayer event.</p> <h2>OPTIONS</h2>
<p>Some of the options within <b>ireminder</b> allow for list inputs, those are meant to be a quoted series of text/numbers.</p>
<dl> 
<dt><b>-ipraytime <i>path</i></b></dt> 
<dd>Specify the path to the ipraytime executable. Unless this options is specified, the script will default to look for the binary in /usr/bin, /usr/local/bin and the current directory.</dd> 
<dt><b>-skip <i>event_name</i></b></dt> 
<dd>Specify name of prayer/event to skip, valid options include &quot;imsaak fajr shorooq zuhr asr maghrib isha&quot; (list ok).</dd> 
<dt><b>-reminder <i>minutes</i></b></dt> 
<dd>Specify prior to how many minutes to remind (list ok).</dd> 
<dt><b>-inplace</b></dt> 
<dd>Specify to print output in-place (without scrolling).</dd> 
<dt><b>-execr <i>cmd</i></b></dt> 
<dd>Specify an external application trigger for reminders. The %m directive is recognized and is substituted with the normal output message or string. The %s directive is recognized and is substituted by the salat's name.</dd> 
<dt><b>-execs <i>cmd</i></b></dt> 
<dd>Specify an external application trigger for when the salat reaches its appointed time (ie. &quot;salat now&quot;). The %m directive is recognized and is substituted with the normal output message or string. The %s directive is recognized and is substituted by the salat's name.</dd> 
<dt><b>-help</b></dt> 
<dd>Produce a help screen.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Here is an example of using <b>ireminder</b> to display a message prayer time, ignoring imsaak and shorooq:</dt> 
<dd> <pre>ireminder -skip &quot;imsaak shorooq&quot; -execs &quot;notify-send -t 1000000 \&quot;Ireminder\&quot; \&quot;It is time for %s.\&quot;&quot; &amp;
    </pre> </dd> 
<dt>Another Example:</dt> 
<dd> <pre>ireminder -execr &quot;xmessage %m&quot; -execs &quot;xmessage %m&quot;
    </pre> </dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs on the web using http://bugs.arabeyes.org</p> <h2>AUTHOR</h2>
<p>Written by Nadim Shaikli as part of the Arabeyes.org project.</p> <h2>COPYRIGHT</h2>
<p><b>iremidner</b> is subject to the GNU General Public License (GPL). <br/> Copyright © 2006, Arabeyes, Nadim Shaikli.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ipraytime/">ipraytime</a>(1) - The underlying prayer times calculator used </b><b>iremidner</b>.</p>
<p>The ITL library (libitl) from the Islamic Tools and Libraries project. It is the underlying requirement for <b>ireminder</b> to function. The ITL library was created and is hosted at <b>www.arabeyes.org</b>.</p>
