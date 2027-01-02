---
title: "pfm_get_event_next(3)"
name: "pfm_get_event_next"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pfm_get_event_next/"
description: "pfm_get_event_next – iterate over events"
---

<p>pfm_get_event_next – iterate over events</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;perfmon/pfmlib.h&gt;
int pfm_get_event_next(int idx);</code></pre><h2>DESCRIPTION</h2>
<p>Events are uniquely identified with opaque integer identifiers. There is no guaranteed order within identifiers. Thus, to list all the events, it is necessary to use iterators.</p>
<p>Events are grouped in tables within the library. A table usually corresponds to a PMU model or family. The library contains support for multiple PMU models, thus it has multiple tables. Based on the host hardware and software environments, tables get activated when the library is initialized via <b>pfm_initialize()</b>. Events from activated tables are called active events. Events from non-activated tables are called supported events.</p>
<p>Event identifiers are usually retrieved via <b>pfm_find_event()</b> or when encoding events.</p>
<p>To iterate over a list of events for a given PMU model, all that is needed is an initial identifier for the PMU. The first event identifier is usually obtained via <b>pfm_get_pmu_info()</b>.</p>
<p>The <b>pfm_get_event_next()</b> function returns the identifier of next supported event after the one passed in <b>idx</b>. This iterator stops when the last event for the PMU is passed as argument, in which case the function returns -1.</p>

<pre>void list_pmu_events(pfm_pmu_t pmu)
{
   struct pfm_event_info info;
   struct pfm_pmu_info pinfo;
   int i, ret;
   memset(&amp;info, 0, sizeof(info));
   memset(&amp;pinfo, 0, sizeof(pinfo));
   info.size = sizeof(info);
   pinfo.size = sizeof(pinfo);
   ret = pfm_get_pmu_info(pmu, &amp;pinfo);
   if (ret != PFM_SUCCESS)
      errx(1, &quot;cannot get pmu info&quot;);
   for (i = pinfo.first_event; i != -1; i = pfm_get_event_next(i)) {
      ret = pfm_get_event_info(i, &amp;info);
      if (ret != PFM_SUCCESS)
        errx(1, &quot;cannot get event info&quot;);
        printf(&quot;%s Event: %s::%s\n&quot;,
               pinfo.present ? &quot;Active&quot; : &quot;Supported&quot;,
               pinfo.name, info.name);
  }
}</pre>
 <h2>RETURN</h2>
<p>The function returns the identifier of the next supported event. It returns -1 when the argument is already the last event for the PMU.</p>
 <h2>ERRORS</h2>
<p>No error code, besides -1, is returned by this function.</p> <h2>SEE ALSO</h2>
<p>pfm_find_event(3)</p> <h2>AUTHOR</h2>
<p>Stephane Eranian &lt;eranian@gmail.com&gt;</p>
