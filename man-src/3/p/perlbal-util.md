---
title: "Perlbal::Util(3)"
name: "perlbal-util"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlbal-util/"
description: "Perlbal::Util – Utility functions internal to Perlbal"
---

<p>Perlbal::Util – Utility functions internal to Perlbal</p> <h3>&quot; rebless &quot;</h3>
<p>Safely re-bless a locked (use fields) hash into another package. Note that for our convenience elsewhere the set of allowable keys for the re-blessed hash will be the union of the keys allowed by its old package and those allowed for the package into which it is blessed.</p>
