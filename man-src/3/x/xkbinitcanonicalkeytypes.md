---
title: "xkbinitcanonicalkeytypes(3)"
name: "xkbinitcanonicalkeytypes"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbinitcanonicalkeytypes/"
description: "XkbInitCanonicalKeyTypes – Set the definitions of the canonical key types in a client map to their default values"
---

<p>XkbInitCanonicalKeyTypes – Set the definitions of the canonical key types in a client map to their default values</p> <h2>SYNOPSIS</h2>
<pre><code>Status XkbInitCanonicalKeyTypes (XkbDescPtr
    xkb, unsigned int which, int
    keypadVMod);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>xkb</i></dt> 
<dd>keyboard description containing client map to initialize</dd> 
<dt><i>which</i></dt> 
<dd>mask of types to initialize</dd> 
<dt><i>keypadVMod</i></dt> 
<dd>index of NumLock virtual modifier</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>XkbInitCanonicalKeyTypes</i> initializes the first XkbNumRequiredTypes key types of the keyboard specified by the <i>xkb</i> parameter to their default values. The <i>which</i> parameter specifies what canonical key types to initialize and is a bitwise inclusive OR of the following masks: XkbOneLevelMask, XkbTwoLevelMask, XkbAlphabeticMask, and XkbKeypadMask. Only those canonical types specified by the <i>which</i> mask are initialized.</p>
<p>If XkbKeypadMask is set in the <i>which</i> parameter, <i>XkbInitCanonicalKeyTypes</i> looks up the NumLock named virtual modifier to determine which virtual modifier to use when initializing the KEYPAD key type. If the NumLock virtual modifier does not exist, <i>XkbInitCanonicalKeyTypes</i> creates it.</p>
<p><i>XkbInitCanonicalKeyTypes</i> normally returns Success. It returns BadAccess if the Xkb extension has not been properly initialized, and BadAccess if the xkb parameter is not valid.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt>Success</dt> 
<dd>The <i>XkbInitCanonicalKeyTypes</i> function return Success if the Xkb extension has been properly initialized and the xkb parameter is valid.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAccess</b></dt> 
<dd>The Xkb extension has not been properly initialized</dd>
</dl>
