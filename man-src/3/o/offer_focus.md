---
title: "offer_focus(3)"
name: "offer_focus"
section: "3"
letter: "o"
url: "/docs/linux/man/3-offer_focus/"
description: "offer_focus – Offers the input focus to a particular object. Allegro game programming library."
---

<p>offer_focus – Offers the input focus to a particular object. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int offer_focus(DIALOG *dialog, int obj, int *focus_obj, int force);</code></pre><h2>DESCRIPTION</h2>
<p>Offers the input focus to a particular object. Normally the function sends the MSG_WANTFOCUS message to query whether the object is willing to accept the focus. However, passing any non-zero value as force argument instructs the function to authoritatively set the focus to the object.</p>
 <h2>SEE ALSO</h2>
<p><b>find_dialog_focus</b>(3alleg4)</p>
