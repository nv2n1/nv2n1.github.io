---
title: "SDL_GetAssertionReport(3)"
name: "sdl_getassertionreport"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getassertionreport/"
description: "SDL_GetAssertionReport – Get a list of all assertion failures."
---

<p>SDL_GetAssertionReport – Get a list of all assertion failures.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_assert.h&gt;
const SDL_AssertData * SDL_GetAssertionReport(void);</code></pre><h2>DESCRIPTION</h2>
<p>This function gets all assertions triggered since the last call to <b>SDL_ResetAssertionReport</b>(), or the start of the program.</p>
<p>The proper way to examine this data looks something like this:</p>

<dl> 
 
<dd> <pre>const SDL_AssertData *item = SDL_GetAssertionReport();
while (item) {
   printf(&quot;'%s', %s (%s:%d), triggered %u times, always ignore: %s.\\n&quot;,
          item-&gt;condition, item-&gt;function, item-&gt;filename,
          item-&gt;linenum, item-&gt;trigger_count,
          item-&gt;always_ignore ? &quot;yes&quot; : &quot;no&quot;);
   item = item-&gt;next;
}
    </pre> </dd>
</dl> <h2>RETURN VALUE</h2>
<p>*) Returns a list of all failed assertions or NULL if the list is empty. This memory should not be modified or freed by the application. This pointer remains valid until the next call to <b>SDL_Quit</b>() or <b>SDL_ResetAssertionReport</b>().</p>
 <h2>THREAD SAFETY</h2>
<p>This function is not thread safe. Other threads calling <b>SDL_ResetAssertionReport</b>() simultaneously, may render the returned pointer invalid.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_ResetAssertionReport</b>(3)</p>
