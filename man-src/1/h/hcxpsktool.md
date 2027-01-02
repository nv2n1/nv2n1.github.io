---
title: "hcxpsktool(1)"
name: "hcxpsktool"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hcxpsktool/"
description: "hcxpsktool – hcx tools set"
---

<p>hcxpsktool – hcx tools set</p> <h2>DESCRIPTION</h2>
<p>hcxpsktool 7.1.2 (C) 2026 ZeroBeat usage: hcxpsktool &lt;options&gt;</p>
<p>options: <b>-c</b> &lt;file&gt; : input PMKID/EAPOL hash file (hashcat <b>-m</b> 22000/22001) <b>-i</b> &lt;file&gt; : input EAPOL hash file (hashcat <b>-m</b> 2500/2501) <b>-j</b> &lt;file&gt; : input EAPOL hash file (john) <b>-z</b> &lt;file&gt; : input PMKID hash file (hashcat <b>-m</b> 16800/16801 and john) <b>-e</b> &lt;char&gt; : input ESSID <b>-b</b> &lt;xdigit&gt; : input MAC access point</p>
<dl> 
 
<dd>format: 112233445566</dd>
</dl>
<p><b>-o</b> &lt;file&gt; : output PSK file</p>
<dl> 
 
<dd>default: stdout output list must be sorted unique!</dd>
</dl>
<p><b>-h</b> : show this help <b>-v</b> : show version</p>
<p><b>--maconly</b> : print only candidates based on ACCESS POINT MAC <b>--noessidcombination</b>: exclude ESSID combinations <b>--netgear</b> : include weak NETGEAR / ORBI / NTGR_VMB / ARLO_VMB / FoxtelHub candidates <b>--spectrum</b> : include weak MySpectrumWiFi / SpectrumSetup / MyCharterWiFi candidates</p>
<dl> 
 
<dd>list will be &gt; 3.3GB</dd>
</dl>
<p><b>--digit10</b> : include weak 10 digit candidates (INFINITUM, ALHN, INEA, VodafoneNet, VIVACOM)</p>
<dl> 
 
<dd>list will be &gt; 1GB</dd>
</dl>
<p><b>--phome</b> : include weak PEGATRON / Vantiva candidates (CBCI, HOME, [SP/XF]SETUP)</p>
<dl> 
 
<dd>list will be &gt; 2.9GB</dd>
</dl>
<p><b>--tenda</b> : include weak Tenda / NOVA / NOVE / BrosTrend candidates <b>--ee</b> : include weak 5GHz-EE / BrightBox / EE / EE-BrightBox candidates</p>
<dl> 
 
<dd>list will be &gt; 1.4GB</dd>
</dl>
<p><b>--eeupper</b> : include weak EE-Hub candidates</p>
<dl> 
 
<dd>list will be &gt; 4.0GB</dd>
</dl>
<p><b>--alticeoptimum</b> : include weak Altice/Optimum candidates (MyAltice, MyOptimum)</p>
<dl> 
 
<dd>list will be &gt; 6.3GB</dd>
</dl>
<p><b>--asus</b> : include weak ASUS RT-AC candidates (ASUS_XX, RT-AC) <b>--weakpass</b> : include weak password candidates <b>--eudate</b> : include complete european dates <b>--usdate</b> : include complete american dates <b>--wpskeys</b> : include complete WPS keys <b>--egn</b> : include Bulgarian EGN <b>--simple</b> : include simple pattern <b>--help</b> : show this help <b>--version</b> : show version</p>
<p>if hcxpsktool recovered your password, you should change it immediately!</p>
