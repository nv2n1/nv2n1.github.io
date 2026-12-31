---
title: "tuned-profiles-compat(7)"
name: "tuned-profiles-compat"
section: "7"
letter: "t"
url: "/docs/linux/man/7-tuned-profiles-compat/"
description: "tuned-profiles-compat – description of profiles provided for backward compatibility"
---

<p>tuned-profiles-compat – description of profiles provided for backward compatibility</p>
 <h2>DESCRIPTION</h2>
<p>These profiles are provided for backward compatibility with the tuned-1x. They are no longer maintained and may be dropped anytime in the future. It's not recommended to use them for purposes other than backward compatibility. Some of them are only aliases to base TuneD profiles. Please do not use the compat profiles on new installations and rather use profiles from base tuned package or other tuned subpackages.</p>
 <h2>PROFILES</h2>
<p>The following profiles are considered compatibility profiles:</p>

<dl> 
<dt><b>default</b></dt> 
<dd>It is the lowest of the available profiles in regard to power saving and only enables CPU and disk plugins of TuneD.  </dd> 
<dt><b>desktop-powersave</b></dt> 
<dd>A power saving profile directed at desktop systems. Enables ALPM power saving for SATA host adapters as well as the CPU, ethernet and disk plugins of TuneD.  </dd> 
<dt><b>server-powersave</b></dt> 
<dd>A power saving profile directed at server systems. Enables ALPM power saving for SATA host adapters, and activates the CPU and disk plugins of TuneD.  </dd> 
<dt><b>laptop-ac-powersave</b></dt> 
<dd>Medium power saving profile directed at laptops running on AC. Enables ALPM power saving for SATA host adapters, WiFi power saving as well as CPU, ethernet and disk plugins of TuneD.  </dd> 
<dt><b>laptop-battery-powersave</b></dt> 
<dd>Strong power saving profile directed at laptops running on battery. Currently an alias to powersave profile.  </dd> 
<dt><b>spindown-disk</b></dt> 
<dd>Strong power saving profile directed at machines with classic HDDs. It enables aggressive disk spin-down. Disk writeback values are increased and disk swappiness is lowered. Log syncing is disabled. All partitions are remounted with 'noatime' option.  </dd> 
<dt><b>enterprise-storage</b></dt> 
<dd>Server profile for high disk throughput performance tuning. Disables power saving mechanisms and enables hugepages. Disk readahead values are increased. CPU governor is set to performance.  </dd>
</dl> <h2>FILES</h2>
<pre><i>/etc/tuned/*</i>
<i>/usr/lib/tuned/*</i>
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tuned/">tuned</a></b>(8) <b><a href="/docs/linux/man/8-tuned-adm/">tuned-adm</a></b>(8) <b><a href="/docs/linux/man/7-tuned-profiles/">tuned-profiles</a></b>(7) <b><a href="/docs/linux/man/7-tuned-profiles-atomic/">tuned-profiles-atomic</a></b>(7) <b>tuned-profiles-sap</b>(7) <b>tuned-profiles-sap-hana</b>(7) <b>tuned-profiles-mssql</b>(7) <b><a href="/docs/linux/man/7-tuned-profiles-oracle/">tuned-profiles-oracle</a></b>(7) <b>tuned-profiles-realtime</b>(7) <b>tuned-profiles-nfv-host</b>(7) <b>tuned-profiles-nfv-guest</b>(7) <b>tuned-profiles-cpu-partitioning</b>(7) <b>tuned-profiles-postgresql</b>(7) <b>tuned-profiles-openshift</b>(7) <b>tuned-profiles-spectrumscale-ece</b>(7)</p> <h2>AUTHOR</h2>
<pre>Jaroslav Škarvada &lt;jskarvad@redhat.com&gt;
Jan Kaluža &lt;jkaluza@redhat.com&gt;
Jan Včelák &lt;jvcelak@redhat.com&gt;
Marcela Mašláňová &lt;mmaslano@redhat.com&gt;
Phil Knirsch &lt;pknirsch@redhat.com&gt;</pre>
