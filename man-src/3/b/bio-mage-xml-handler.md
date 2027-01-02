---
title: "Bio::MAGE::XML::Handler(3)"
name: "bio-mage-xml-handler"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-mage-xml-handler/"
description: "Bio::MAGE::XML::Handler"
---

<dl> 
<dt>start_element_objecthandler($handler)</dt> 
<dd>Use this method to get/set the start handler that will be called to process Bio::MAGE objects as they are created. $handler must be instances of the Bio::MAGE::XMLUtils::ObjectHandlerI class. <p>Calling start_element <b>objecthandler()</b> with no arguments returns a reference to the currently registered Bio::MAGE::XMLUtils::ObjectHandlerI object.</p> </dd> 
<dt>end_element_objecthandler($handler)</dt> 
<dd>Use this method to get/set the end handler that will be called to process Bio::MAGE objects as they are finished (when the end tag event occurs. $handler must be instances of the Bio::MAGE::XMLUtils::ObjectHandlerI class. <p>Calling <b>end_element_objecthandler()</b> with no arguments returns a reference to the currently registered Bio::MAGE::XMLUtils::ObjectHandlerI object.</p> </dd> 
<dt>character_objecthandler($handler)</dt> 
<dd>Use this method to get/set the start handler that will be called to process character data as it is . $handler must be instances of the Bio::MAGE::XMLUtils::ObjectHandlerI class. <p>Calling <b>character_objecthandler()</b> with no arguments returns a reference to the currently registered Bio::MAGE::XMLUtils::ObjectHandlerI object.</p> </dd>
</dl> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 140:</dt> 
<dd>'=item' outside of any '=over' <p>=over without closing =back</p> </dd>
</dl>
