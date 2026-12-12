---

title: "apt-mirror(1)"
name: "apt-mirror"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apt-mirror/"
description: "apt-mirror - apt sources mirroring tool"
---

apt-mirror - apt sources mirroring tool 

<h2>SYNOPSIS</h2>

 apt-mirror [configfile]

<h2>DESCRIPTION</h2>

 A small and efficient tool that lets you mirror a part of or the whole Debian GNU/Linux distribution or any other apt sources. 

 Main features: 
&nbsp;*&nbsp;It uses a config similar to apts&nbsp;<i>sources.list</i> 
&nbsp;*&nbsp;It's fully pool comply 
&nbsp;*&nbsp;It supports multithreaded downloading 
&nbsp;*&nbsp;It supports multiple architectures at the same time 
&nbsp;*&nbsp;It can automatically remove unneeded files 
&nbsp;*&nbsp;It works well on overloaded channel to internet 
&nbsp;*&nbsp;It never produces an inconsistent mirror including while mirroring 
&nbsp;*&nbsp;It works on all&nbsp;POSIX&nbsp;complied systems with perl and wget

<h2>COMMENTS</h2>

 apt-mirror uses <i>/etc/apt-mirror.list</i> as a configuration file. By default it is tuned to official debian mirror in Finland. Change it for your needs. 

 After you setup the configuration file you may run as root: 

 <pre>
    # su - apt-mirror -c apt-mirror
</pre> 

 Or uncomment line in <i>/etc/cron.d/apt-mirror</i> to enable daily mirror upgrades.

<h2>FILES</h2>

 <i>/etc/apt-mirror.list</i> 
&nbsp;&nbsp;Main configuration file 

 <i>/etc/cron.d/apt-mirror</i> 
&nbsp;&nbsp;Cron configuration template 

 <i>/var/spool/apt-mirror/mirror</i> 
&nbsp;&nbsp;Mirror places here 

 <i>/var/spool/apt-mirror/skel</i> 
&nbsp;&nbsp;Place for temporarily downloaded indexes 

 <i>/var/spool/apt-mirror/var</i> 
&nbsp;&nbsp;Log files placed here. URLs and&nbsp;MD5&nbsp;summs also here.

<h2>KNOWN BUGS</h2>

 Do not specify default http port (80) explicitly. (i.e. deb <a rel="nofollow" HREF="http://server:80/">http://server:80/</a> sid ...)

<h2>AUTHOR</h2>

 Dmitry N. Hramtsov &lt;hdn [at] nsu.ru&gt;
