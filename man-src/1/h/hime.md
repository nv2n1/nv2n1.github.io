---
title: "hime(1)"
name: "hime"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hime/"
description: "hime – an input method server"
---

<p>hime – an input method server</p> <h2>SYNOPSIS</h2>
<pre><code>hime [-h|-v|--version]</code></pre><h2>DESCRIPTION</h2>
<p><b>hime</b> is an input method(IM) server, which focused mainly on Traditional Chinese. It is also very useful for Simplified Chinese, Japanese, and many other languages. IM table format of hime is almost as same as those of scim and xcin. Users may append their IMs to hime very easily.</p>
<p>If you are looking for configuration tool of hime, please see the manpage of <b>hime-setup</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, -v, --version</b></dt> 
<dd>Show version of hime.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/usr/share/hime/table/gtab.list</dt> 
<dd>Input methods available for hime. You may copy it to $HOME/.config/hime/ and edit it as you like. If you have no $HOME/.config/hime/gtab.list, /usr/share/hime/table/gtab.list will be used.</dd> 
<dt>/usr/share/hime/script/utf8-edit</dt> 
<dd>A file helps hime finding text editors when needed. You may add any UTF-8 compatible text editor to it.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>LC_CTYPE</dt> 
<dd>For bash: export LC_CTYPE=zh_TW.UTF-8 <br/> For csh: setenv LC_CTYPE zh_TW.UTF-8</dd> 
<dt>XMODIFIERS</dt> 
<dd>For bash: export XMODIFIERS=@im=hime <br/> For csh: setenv XMODIFIERS @im=hime</dd> 
<dt>GTK_IM_MODULE</dt> 
<dd>For bash: export GTK_IM_MODULE=hime <br/> For csh: setenv GTK_IM_MODULE hime</dd> 
<dt>QT_IM_MODULE</dt> 
<dd>For bash: export QT_IM_MODULE=hime <br/> For csh: setenv QT_IM_MODULE hime</dd> 
<dt>HIME_CONNECT_MSG_ON</dt> 
<dd>Display messages for socket connections.</dd> 
<dt>HIME_DBG_TMP</dt> 
<dd>Display additional debug messages.</dd> 
<dt>HIME_ERR_COREDUMP</dt> 
<dd>Option for debugging.</dd> 
<dt>HIME_IM_CLIENT_NO_AUTO_EXEC</dt> 
<dd>Disable auto-evoke in hime protocol.</dd> 
<dt>HIME_OUTPUT_FILTER</dt> 
<dd>Assign output filter to process data before the IM server send them to clients.</dd> 
<dt>HIME_TABLE_DIR</dt> 
<dd>Assign directory for IM tables other then /usr/share/hime/table.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>hime-setup</b>(1), <b>hime-cin2gtab</b>(1), <b>hime-phoa2d</b>(1), <b>hime-juyin-learn</b>(1), <b>hime-message</b>(1)</p> <h2>AUTHORS</h2>
<dl> 
<dt>Edward Der-Hua Liu</dt> 
<dd>Wrote hime and associated tools.</dd> 
<dt>Friend of Chanjei IM, Malaysia &lt;www.chinesecj.com&gt;</dt> 
<dd>Author of original Chanjei IM version 5 table.</dd> 
<dt>Dayi Co., Ltd. &lt;http://www.dayi.com&gt;</dt> 
<dd>Author of Dayi IM.</dd>
</dl>
