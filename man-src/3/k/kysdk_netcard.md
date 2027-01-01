---
title: "kysdk_NetCard(3)"
name: "kysdk_netcard"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kysdk_netcard/"
description: "kysdk.NetCard – Network card information class used to get network card list, check if a specified network card is in UP state, get the list of network cards currently in link up state, get the physical MAC address..."
---

<p>kysdk.NetCard – Network card information class used to get network card list, check if a specified network card is in UP state, get the list of network cards currently in link up state, get the physical MAC address of a specified network card, get the first IPv4 address of a specified network card, get all IPv4 addresses of a specified network card, get the first IPv6 address of a specified network card, get all IPv6 addresses of a specified network card, get the wired/wireless type of a specified network card, and get the vendor name and device model of a specified network card</p>
 <h2>SYNOPSIS</h2>
<p>Inherits kysdk.Base.</p><h3>Public Member Functions</h3><p>def __init__ (self) def getNetCardName (self) Get all network cards in the system def getNetCardUp (self, netcard_name) Check if the specified network card is in UP state def getNetCardUpcards (self) Get the list of network cards currently in link up state def getNetCardPhymac (self, netcard_name) Get the physical MAC address of the specified network card def getNetCardPrivateIPv4 (self, netcard_name) Get the first IPv4 address of the specified network card def getNetCardIPv4 (self, netcard_name) Get all IPv4 addresses of the specified network card def getNetCardPrivateIPv6 (self, netcard_name) Get the first IPv6 address of the specified network card def getNetCardType (self, netcard_name) Get the wired/wireless type of the specified network card def getNetCardProduct (self, netcard_name) Get the vendor name and device model of the specified network card def getNetCardIPv6 (self, netcard_name) Get all IPv6 addresses of the specified network card</p><h3>Additional Inherited Members</h3><h2>Detailed Description</h2>
<p>Network card information class used to get network card list, check if a specified network card is in UP state, get the list of network cards currently in link up state, get the physical MAC address of a specified network card, get the first IPv4 address of a specified network card, get all IPv4 addresses of a specified network card, get the first IPv6 address of a specified network card, get all IPv6 addresses of a specified network card, get the wired/wireless type of a specified network card, and get the vendor name and device model of a specified network card</p>
 <h2>Member Function Documentation</h2> <h3>def kysdk.NetCard.getNetCardIPv4 ( self, netcard_name)</h3>
<p>Get all IPv4 addresses of the specified network card</p>
<p><b>Parameters</b></p>
<p><i>netcard_name</i> Network card name, such as eno1</p>
<p><b>Returns</b></p>
<p>List of IPv4 addresses</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.NetCard.getNetCardIPv6 ( self, netcard_name)</h3>
<p>Get all IPv6 addresses of the specified network card</p>
<p><b>Parameters</b></p>
<p><i>netcard_name</i> Network card name, such as eno1</p>
<p><b>Returns</b></p>
<p>List of IPv6 addresses</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.NetCard.getNetCardName ( self)</h3>
<p>Get all network cards in the system</p>
<p><b>Returns</b></p>
<p>List of network card names</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.NetCard.getNetCardPhymac ( self, netcard_name)</h3>
<p>Get the physical MAC address of the specified network card</p>
<p><b>Parameters</b></p>
<p><i>netcard_name</i> Network card name, such as eno1</p>
<p><b>Returns</b></p>
<p>Physical MAC address</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.NetCard.getNetCardPrivateIPv4 ( self, netcard_name)</h3>
<p>Get the first IPv4 address of the specified network card</p>
<p><b>Parameters</b></p>
<p><i>netcard_name</i> Network card name, such as eno1</p>
<p><b>Returns</b></p>
<p>IPv4 address</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.NetCard.getNetCardPrivateIPv6 ( self, netcard_name)</h3>
<p>Get the first IPv6 address of the specified network card</p>
<p><b>Parameters</b></p>
<p><i>netcard_name</i> Network card name, such as eno1</p>
<p><b>Returns</b></p>
<p>IPv6 address</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.NetCard.getNetCardProduct ( self, netcard_name)</h3>
<p>Get the vendor name and device model of the specified network card</p>
<p><b>Parameters</b></p>
<p><i>netcard_name</i> Network card name, such as eno1</p>
<p><b>Returns</b></p>
<p>Vendor name and device model of the network card</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.NetCard.getNetCardType ( self, netcard_name)</h3>
<p>Get the wired/wireless type of the specified network card</p>
<p><b>Parameters</b></p>
<p><i>netcard_name</i> Network card name, such as eno1</p>
<p><b>Returns</b></p>
<p>0 for wired, 1 for wireless</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.NetCard.getNetCardUp ( self, netcard_name)</h3>
<p>Check if the specified network card is in UP state</p>
<p><b>Parameters</b></p>
<p><i>netcard_name</i> Network card name, such as eno1</p>
<p><b>Returns</b></p>
<p>1 if Up, 0 if Down</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.NetCard.getNetCardUpcards ( self)</h3>
<p>Get the list of network cards currently in link up state</p>
<p><b>Returns</b></p>
<p>List of network cards in link up state</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for kysdk.py from the source code.</p>
