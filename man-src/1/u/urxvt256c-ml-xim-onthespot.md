---

title: "urxvt256c-ml-xim-onthespot(1)"
name: "urxvt256c-ml-xim-onthespot"
section: "1"
letter: "u"
url: "/docs/linux/man/1-urxvt256c-ml-xim-onthespot/"
description: "xim-onthespot - implement XIM \"on-the-spot\" behaviour"
---

xim-onthespot - implement XIM &quot;on-the-spot&quot; behaviour 

<h2>DESCRIPTION</h2>

 This perl extension implements OnTheSpot editing. It does not work perfectly, and some input methods don't seem to work well with OnTheSpot editing in general, but it seems to work at least for SCIM and kinput2. 

 You enable it by specifying this extension and a preedit style of <tt>&quot;OnTheSpot&quot;</tt>, i.e.: 

 <pre>
   urxvt -pt OnTheSpot -pe xim-onthespot
</pre>
