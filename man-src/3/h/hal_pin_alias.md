---
title: "hal_pin_alias(3)"
name: "hal_pin_alias"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hal_pin_alias/"
description: "hal_pin_alias – creates an alternate name for a pin"
---

<p>hal_pin_alias – creates an alternate name for a pin</p>
 <h2>SYNTAX</h2>
<p>int <b>hal_pin_alias</b>(const char *<b>original_name</b>, const char *<b>alias</b>);</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>original_name</i></dt> 
<dd>The original name of the pin  </dd> 
<dt><i>alias</i></dt> 
<dd>The alternate name that may be used to refer to the pin, or NULL to remove any alternate name.  </dd>
</dl> <h2>DESCRIPTION</h2>
<p>A pin may have two names: the original name (the one that was passed to a <b>hal_pin_new</b> function) and an alias.</p>
<p>Usually, aliases are for the convenience of users and should be created and destroyed via halcmd. However, in some cases it is sensible to create aliases directly in a component. These cases include the case where a pin is renamed, to preserve compatibility with old versions.</p>
 <h2>RETURN VALUE</h2>
<p>Returns a HAL status code.</p>
 <h2>SEE ALSO</h2>
<p><b>hal_param_alias</b>(3)</p>
