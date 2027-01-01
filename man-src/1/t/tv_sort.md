---

title: "tv_sort(1)"
name: "tv_sort"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tv_sort/"
description: "tv_sort – Sort XMLTV listings files by date, and add stop times."
---

<p>tv_sort – Sort XMLTV listings files by date, and add stop times.</p> <h2>SYNOPSIS</h2>
<pre><code>tv_sort [--help] [--by-channel] [--output FILE] [FILE...]</code></pre><h2>DESCRIPTION</h2>
<p>Read XMLTV data and write out the same data sorted in date order. Where stop times of programmes are missing, guess them from the start time of the next programme on the same channel. For the last programme of a channel, no stop time can be added.</p>
<p>Tv_sort also performs some sanity checks such as making sure no two programmes on the same channel overlap.</p>
<p><b>--output FILE</b> write to FILE rather than standard output</p>
<p><b>--by-channel</b> sort first by channel id, then by date within each <br/> channel.</p>
<p><b>--duplicate-error</b> If the input contains the same programme more than once, <br/> consider this as an error. Default is to silently <br/> ignore duplicate entries.</p>
<p>The time sorting is by start time, then by stop time. Without <b>--by-channel</b>, if start times and stop times are equal then two programmes are sorted by internal channel id. With <b>--by-channel</b>, channel id is compared first and then times.</p>
<p>You can think of tv_sort as converting XMLTV data into a canonical form, useful for diffing two files.</p> <h2>EXAMPLES</h2>
<p>At a typical Unix shell or Windows command prompt:</p>
<dl> 
<dt>tv_sort &lt;in.xml &gt;out.xml</dt> 
 
<dt>tv_sort in.xml --output out.xml</dt> 

</dl>
<p>These are different ways of saying the same thing.</p> <h2>AUTHOR</h2>
<p>Ed Avis, ed@membled.com</p>
