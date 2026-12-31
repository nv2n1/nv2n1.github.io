---

title: "urxvt-xim-onthespot(1)"
name: "urxvt-xim-onthespot"
section: "1"
letter: "u"
url: "/docs/linux/man/1-urxvt-xim-onthespot/"
description: "xim-onthespot – implement XIM \"on-the-spot\" behaviour"
---

<p>xim-onthespot – implement XIM &quot;on-the-spot&quot; behaviour</p> <h2>DESCRIPTION</h2>
<p>This perl extension implements OnTheSpot editing. It does not work perfectly, and some input methods don't seem to work well with OnTheSpot editing in general, but it seems to work at least for SCIM and kinput2.</p>
<p>You enable it by specifying this extension and a preedit style of &quot;OnTheSpot&quot;, i.e.:</p>

<pre>   urxvt -pt OnTheSpot -pe xim-onthespot
</pre>
