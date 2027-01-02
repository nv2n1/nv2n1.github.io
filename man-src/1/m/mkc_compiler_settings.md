---
title: "mkc_compiler_settings(1)"
name: "mkc_compiler_settings"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkc_compiler_settings/"
description: "mkc_compiler_settings – generates initial settings for C/C++ compiler"
---

<p>mkc_compiler_settings – generates initial settings for C/C++ compiler</p> <h2>SYNOPSIS</h2>
<pre><code>mkc_compiler_settings</code></pre><h2>DESCRIPTION</h2>
<p><b>mkc_compiler_settings</b> checks compiler capabilities and store initial settings required by <b>mk-configure</b> to <br/> <i>~/.mkcmake/mkc_imp.cc_${CC_TYPE}-${CC_VERSION}.mk</i> or <br/> <i>~/.mkcmake/mkc_imp.cxx_${CXX_TYPE}-${CXX_VERSION}.mk</i> files for C and C++ compilers respectively.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>CC</b></dt> 
<dd>C compiler to check.</dd> 
<dt><b>CXX</b></dt> 
<dd>C++ compiler to check.</dd> 
<dt><b>USE_CC_COMPILERS</b></dt> 
<dd>A space-separated list of C compilers to check. This variable has higher priority than <i>CC</i>.</dd> 
<dt><b>USE_CXX_COMPILERS</b></dt> 
<dd>A space-separated list of C++ compilers to check. This variable has higher priority than <i>CXX</i>.</dd>
</dl> <h2>AUTHOR</h2>
<p>Aleksey Cheusov &lt;vle@gmx.net&gt;</p>
