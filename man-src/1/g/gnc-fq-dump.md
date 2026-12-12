---

title: "gnc-fq-dump(1)"
name: "gnc-fq-dump"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnc-fq-dump/"
description: "gnc-fq-dump - Print out data from the F::Q module"
---

gnc-fq-dump<tt>&nbsp;&nbsp;&nbsp;&nbsp;</tt>- Print out data from the F::Q module
 

<h2>SYNOPSIS</h2>

 <pre>
    gnc-fq-dump yahoo CSCO JNPR
    gnc-fq-dump yahoo BAESY.PK
    gnc-fq-dump europe 48406.PA 13000.PA
    gnc-fq-dump vwd 632034
    gnc-fq-dump ftportfolios FKYGTX
</pre>

<h2>DESCRIPTION</h2>

 This program obtains information from Finance::Quote about any specified stock, and then dumps it to the screen in annotated form. This will allow someone to see what is returned, and whether it provides all the information needed by Gnucash.
