---
title: "ALLEGRO_DATE(3)"
name: "allegro_date"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_date/"
description: "ALLEGRO_DATE – Defined to a number with the release date of Allegro."
---

<p>ALLEGRO_DATE – Defined to a number with the release date of Allegro.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
#define ALLEGRO_DATE</code></pre><h2>DESCRIPTION</h2>
<p>Defined to an integer containing the release date of Allegro in the packed format `yyyymmdd'. Example:</p>

<pre>   const int year = ALLEGRO_DATE / 10000;
   const int month = (ALLEGRO_DATE / 100) % 100;
   const int day = ALLEGRO_DATE % 100;
   
   allegro_message(&quot;Year %d, month %d, day %d\n&quot;,
      year, month, day);</pre>
