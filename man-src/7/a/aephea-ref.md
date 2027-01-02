---
title: "aephea-ref(7)"
name: "aephea-ref"
section: "7"
letter: "a"
url: "/docs/linux/man/7-aephea-ref/"
description: "aephea-ref – A description of the Aephea definitions for referencing"
---

<p>aephea-ref – A description of the Aephea definitions for referencing</p> <h2>DESCRIPTION</h2><p>The following definitions are used by the Aephea simpledocument class as well as the Portable Unix Documentation (pud) manual and faq classes (see <b>pud-man(7)</b> and <b>pud-faq(7)</b>).</p> <h2>MACROS</h2><p> <br/> <b>\refload#2</b> <br/> <br/> <br/> <b>\refloadx#2</b> <br/> <br/> <br/> Both macros take as first argument a label that uniquely defines the reference. The second argument is a vararg containing key-value pairs.</p>
<p>These macros are usually not needed in Aephea classes; they are lower level facilities. <br/>
</p>
<p> <br/> <b>\ref#2</b> <br/> The first argument is a label. The second argument should be a key associated with that label. The result is the value associated with the label/key pair.</p>
<p>These macros are usually not needed in Aephea classes; they are lower level facilities used by high level Aephea definitions (e.g. \iref#2<b>,</b> <b>and \secref#1</b>). <br/>
</p>
<p> <br/> <b>\refcaption#1</b> <br/> <br/> <br/> <b>\refnumber#1</b> <br/> <br/> <br/> <b>\reflevel#1</b> <br/> <br/> <br/> The argument is a label. The result is respectively the caption, number, or level associated with that label. <br/>
</p>
<p> <br/> \<b>reference#1</b> <br/> <br/> <br/> \<b>refer#1</b> <br/> <br/> <br/> The first associates a number with the label that is in the first argument, and prints it inbeween square brackets. The label is anchored to this location. The second outputs the associated number inbetween brackets, and makes it carry a link to the anchor. For example, I am about to create a link [1] and another link [2] to the items appearing below.</p>
<p>[1] The first reference.</p>
<p>[2] The second reference.</p>
<p>If you prefer another bibliography style, find the macros and adapt them according to your needs - they are very simple.</p>
<p>\reference#2<b> currently writes data to the file \__fnbase__.zmr</b>, to be read back in using a \load{\__fnbase__.zmr}<b> statement.</b> <b>This is automatically done when using any of the Aephea classes.</b> <br/>
</p>
