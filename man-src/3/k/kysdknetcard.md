---
title: "KySdkNetCard(3)"
name: "kysdknetcard"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kysdknetcard/"
description: "KySdkNetCard – D-Bus signal class for generating network card information"
---

<p>KySdkNetCard – D-Bus signal class for generating network card information</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kysdkdbus.h&gt;</code></pre><p>Inherits from QObject.</p><h2>DESCRIPTION</h2>
<p><b>KySdkNetCard</b> class is mainly used to generate D-Bus signals for network card information, including getting network card list, MAC address, IP address, subnet mask, gateway, DNS servers, connection status, speed, duplex mode, and other network interface information.</p> <h2>PUBLIC SLOTS</h2>
<p><b>QStringList getNetCardList () const</b></p> <p>Get the list of all network cards.</p>
<p><b>Return value:</b></p> <dl> 
<dt><b>QStringList</b></dt> 
<dd>List of network card names</dd>
</dl> <p><b>QString getNetCardMacAddress (const QString cardName) const</b></p> <p>Get the MAC address of the specified network card.</p>
<p><b>Parameters:</b></p> <dl> 
<dt><b>cardName</b></dt> 
<dd>Network card name</dd>
</dl> <p><b>Return value:</b></p> <dl> 
<dt><b>QString</b></dt> 
<dd>MAC address of the network card</dd>
</dl> <p><b>QString getNetCardIpAddress (const QString cardName) const</b></p> <p>Get the IP address of the specified network card.</p>
<p><b>Parameters:</b></p> <dl> 
<dt><b>cardName</b></dt> 
<dd>Network card name</dd>
</dl> <p><b>Return value:</b></p> <dl> 
<dt><b>QString</b></dt> 
<dd>IP address of the network card</dd>
</dl> <p><b>QString getNetCardSubnetMask (const QString cardName) const</b></p> <p>Get the subnet mask of the specified network card.</p>
<p><b>Parameters:</b></p> <dl> 
<dt><b>cardName</b></dt> 
<dd>Network card name</dd>
</dl> <p><b>Return value:</b></p> <dl> 
<dt><b>QString</b></dt> 
<dd>Subnet mask of the network card</dd>
</dl> <p><b>QString getNetCardGateway (const QString cardName) const</b></p> <p>Get the gateway of the specified network card.</p>
<p><b>Parameters:</b></p> <dl> 
<dt><b>cardName</b></dt> 
<dd>Network card name</dd>
</dl> <p><b>Return value:</b></p> <dl> 
<dt><b>QString</b></dt> 
<dd>Gateway of the network card</dd>
</dl> <p><b>QStringList getNetCardDnsServers (const QString cardName) const</b></p> <p>Get the DNS servers of the specified network card.</p>
<p><b>Parameters:</b></p> <dl> 
<dt><b>cardName</b></dt> 
<dd>Network card name</dd>
</dl> <p><b>Return value:</b></p> <dl> 
<dt><b>QStringList</b></dt> 
<dd>DNS server addresses list</dd>
</dl> <p><b>bool isNetCardConnected (const QString cardName) const</b></p> <p>Check if the specified network card is connected.</p>
<p><b>Parameters:</b></p> <dl> 
<dt><b>cardName</b></dt> 
<dd>Network card name</dd>
</dl> <p><b>Return value:</b></p> <dl> 
<dt><b>bool</b></dt> 
<dd>Connection status (true if connected, false otherwise)</dd>
</dl> <p><b>int getNetCardSpeed (const QString cardName) const</b></p> <p>Get the speed of the specified network card.</p>
<p><b>Parameters:</b></p> <dl> 
<dt><b>cardName</b></dt> 
<dd>Network card name</dd>
</dl> <p><b>Return value:</b></p> <dl> 
<dt><b>int</b></dt> 
<dd>Speed of the network card in Mbps</dd>
</dl> <p><b>QString getNetCardDuplexMode (const QString cardName) const</b></p> <p>Get the duplex mode of the specified network card.</p>
<p><b>Parameters:</b></p> <dl> 
<dt><b>cardName</b></dt> 
<dd>Network card name</dd>
</dl> <p><b>Return value:</b></p> <dl> 
<dt><b>QString</b></dt> 
<dd>Duplex mode (&quot;full&quot;, &quot;half&quot;, or &quot;unknown&quot;)</dd>
</dl> <h2>EXAMPLE USAGE</h2>
<pre>#include &lt;kysdkdbus.h&gt;
#include &lt;QCoreApplication&gt;
#include &lt;QDebug&gt;
int main(int argc, char *argv[])
{
    QCoreApplication app(argc, argv);
    
    KySdkNetCard netCardInfo;
    
    // Get network card list
    QStringList netCards = netCardInfo.getNetCardList();
    qDebug() &lt;&lt; &quot;Network cards:&quot; &lt;&lt; netCards;
    
    // Get information of the first network card
    if (!netCards.isEmpty()) {
        QString cardName = netCards.first();
        
        QString macAddr = netCardInfo.getNetCardMacAddress(cardName);
        QString ipAddr = netCardInfo.getNetCardIpAddress(cardName);
        QString subnetMask = netCardInfo.getNetCardSubnetMask(cardName);
        QString gateway = netCardInfo.getNetCardGateway(cardName);
        QStringList dnsServers = netCardInfo.getNetCardDnsServers(cardName);
        bool isConnected = netCardInfo.isNetCardConnected(cardName);
        int speed = netCardInfo.getNetCardSpeed(cardName);
        QString duplexMode = netCardInfo.getNetCardDuplexMode(cardName);
        
        qDebug() &lt;&lt; &quot;Network card:&quot; &lt;&lt; cardName;
        qDebug() &lt;&lt; &quot;  MAC Address:&quot; &lt;&lt; macAddr;
        qDebug() &lt;&lt; &quot;  IP Address:&quot; &lt;&lt; ipAddr;
        qDebug() &lt;&lt; &quot;  Subnet Mask:&quot; &lt;&lt; subnetMask;
        qDebug() &lt;&lt; &quot;  Gateway:&quot; &lt;&lt; gateway;
        qDebug() &lt;&lt; &quot;  DNS Servers:&quot; &lt;&lt; dnsServers;
        qDebug() &lt;&lt; &quot;  Connected:&quot; &lt;&lt; isConnected;
        qDebug() &lt;&lt; &quot;  Speed:&quot; &lt;&lt; speed &lt;&lt; &quot;Mbps&quot;;
        qDebug() &lt;&lt; &quot;  Duplex Mode:&quot; &lt;&lt; duplexMode;
    }
    
    return 0;
}</pre> <h2>NOTES</h2>
<ul> <li>IP address, subnet mask, and gateway are returned as string format</li> <li>DNS servers are returned as a list of string addresses</li> <li>Speed is returned in Mbps (Megabits per second)</li> <li>Duplex mode can be &quot;full&quot;, &quot;half&quot;, or &quot;unknown&quot;</li> <li>Connection status returns true if the network card is active and connected</li>
</ul> <h2>SEE ALSO</h2>
<p><b>QObject</b>(3qt5), <b>D-Bus</b>(1), <b><a href="/docs/linux/man/8-ifconfig/">ifconfig</a></b>(8), <b><a href="/docs/linux/man/8-ip/">ip</a></b>(8), <b><a href="/docs/linux/man/1-nmcli/">nmcli</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Generated automatically by Doxygen for kysdkdbus.h from the source code.</p>
