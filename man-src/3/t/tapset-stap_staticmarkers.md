---
title: "tapset::stap_staticmarkers(3)"
name: "tapset-stap_staticmarkers"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-stap_staticmarkers/"
description: "tapset::stap_staticmarkers – systemtap stap_staticmarkers tapset"
---

<p>tapset::stap_staticmarkers – systemtap stap_staticmarkers tapset</p>
 <h2>DESCRIPTION</h2>
<dl> 
<dt><b>stap.pass0</b></dt> 
<dd>Starting stap pass0 (parsing command line arguments)</dd>
<dd>See <i>probe::stap.pass0</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>stap.pass0.end</b></dt> 
<dd>Finished stap pass0 (parsing command line arguments)</dd>
<dd>See <i>probe::stap.pass0.end</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>stap.pass1a</b></dt> 
<dd>Starting stap pass1 (parsing user script)</dd>
<dd>See <i>probe::stap.pass1a</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>stap.pass1b</b></dt> 
<dd>Starting stap pass1 (parsing library scripts)</dd>
<dd>See <i>probe::stap.pass1b</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>stap.pass1.end</b></dt> 
<dd>Finished stap pass1 (parsing scripts)</dd>
<dd>See <i>probe::stap.pass1.end</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>stap.pass2</b></dt> 
<dd>Starting stap pass2 (elaboration)</dd>
<dd>See <i>probe::stap.pass2</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>stap.pass2.end</b></dt> 
<dd>Finished stap pass2 (elaboration)</dd>
<dd>See <i>probe::stap.pass2.end</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>stap.pass3</b></dt> 
<dd>Starting stap pass3 (translation to C)</dd>
<dd>See <i>probe::stap.pass3</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>stap.pass3.end</b></dt> 
<dd>Finished stap pass3 (translation to C)</dd>
<dd>See <i>probe::stap.pass3.end</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>stap.pass4</b></dt> 
<dd>Starting stap pass4 (compile C code into kernel module)</dd>
<dd>See <i>probe::stap.pass4</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>stap.pass4.end</b></dt> 
<dd>Finished stap pass4 (compile C code into kernel module)</dd>
<dd>See <i>probe::stap.pass4.end</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>stap.pass5</b></dt> 
<dd>Starting stap pass5 (running the instrumentation)</dd>
<dd>See <i>probe::stap.pass5</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>stap.pass5.end</b></dt> 
<dd>Finished stap pass5 (running the instrumentation)</dd>
<dd>See <i>probe::stap.pass5.end</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>stap.pass6</b></dt> 
<dd>Starting stap pass6 (cleanup)</dd>
<dd>See <i>probe::stap.pass6</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>stap.pass6.end</b></dt> 
<dd>Finished stap pass6 (cleanup)</dd>
<dd>See <i>probe::stap.pass6.end</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>stap.cache_clean</b></dt> 
<dd>Removing file from stap cache</dd>
<dd>See <i>probe::stap.cache_clean</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>stap.cache_add_mod</b></dt> 
<dd>Adding kernel instrumentation module to cache</dd>
<dd>See <i>probe::stap.cache_add_mod</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>stap.cache_add_src</b></dt> 
<dd>Adding C code translation to cache</dd>
<dd>See <i>probe::stap.cache_add_src</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>stap.cache_add_nss</b></dt> 
<dd>Add NSS (Network Security Services) information to cache</dd>
<dd>See <i>probe::stap.cache_add_nss</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>stap.cache_get</b></dt> 
<dd>Found item in stap cache</dd>
<dd>See <i>probe::stap.cache_get</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>stap.system</b></dt> 
<dd>Starting a command from stap</dd>
<dd>See <i>probe::stap.system</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>stap.system.spawn</b></dt> 
<dd>stap spawned new process</dd>
<dd>See <i>probe::stap.system.spawn</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>stap.system.return</b></dt> 
<dd>Finished a command from stap</dd>
<dd>See <i>probe::stap.system.return</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>staprun.insert_module</b></dt> 
<dd>Inserting SystemTap instrumentation module</dd>
<dd>See <i>probe::staprun.insert_module</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>staprun.remove_module</b></dt> 
<dd>Removing SystemTap instrumentation module</dd>
<dd>See <i>probe::staprun.remove_module</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>staprun.send_control_message</b></dt> 
<dd>Sending a control message</dd>
<dd>See <i>probe::staprun.send_control_message</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>stapio.receive_control_message</b></dt> 
<dd>Received a control message</dd>
<dd>See <i>probe::stapio.receive_control_message</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>probe::stap.pass0</i>(3stap), <i>probe::stap.pass0.end</i>(3stap), <i>probe::stap.pass1a</i>(3stap), <i>probe::stap.pass1b</i>(3stap), <i>probe::stap.pass1.end</i>(3stap), <i>probe::stap.pass2</i>(3stap), <i>probe::stap.pass2.end</i>(3stap), <i>probe::stap.pass3</i>(3stap), <i>probe::stap.pass3.end</i>(3stap), <i>probe::stap.pass4</i>(3stap), <i>probe::stap.pass4.end</i>(3stap), <i>probe::stap.pass5</i>(3stap), <i>probe::stap.pass5.end</i>(3stap), <i>probe::stap.pass6</i>(3stap), <i>probe::stap.pass6.end</i>(3stap), <i>probe::stap.cache_clean</i>(3stap), <i>probe::stap.cache_add_mod</i>(3stap), <i>probe::stap.cache_add_src</i>(3stap), <i>probe::stap.cache_add_nss</i>(3stap), <i>probe::stap.cache_get</i>(3stap), <i>probe::stap.system</i>(3stap), <i>probe::stap.system.spawn</i>(3stap), <i>probe::stap.system.return</i>(3stap), <i>probe::staprun.insert_module</i>(3stap), <i>probe::staprun.remove_module</i>(3stap), <i>probe::staprun.send_control_message</i>(3stap), <i>probe::stapio.receive_control_message</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
