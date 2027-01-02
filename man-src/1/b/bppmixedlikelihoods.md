---
title: "bppmixedlikelihoods(1)"
name: "bppmixedlikelihoods"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bppmixedlikelihoods/"
description: "bppmixedlikelihoods – Computation of site per site likelihoods of components of mixture models."
---

<p>bppmixedlikelihoods – Computation of site per site likelihoods of components of mixture models.</p>
 <h2>SYNOPSIS</h2>
<pre><code>bppmixedlikelihood [options]</code></pre><h2>AVAILABILITY</h2>
<p>All UNIX flavors</p>
 <h2>DESCRIPTION</h2>
<p>On the basis of a mixed model, bppmixedlikelihood computes the likelihood of each site for each submodel of the mixture. This is done with homogeneous and non-homogeneous modelings. If the mixture is based on several values of a parameter, the site per site a posteriori probabilities and average value of this parameter are computed.</p>
 <h2>OPTIONS</h2>
<p>You should refer to 'info bppsuite' or to the online manual of bppsuite for a complete list of available options.</p>

<dl> 
<dt>--noninteractive</dt> 
<dd> <p>generates output for redirection in a file.</p>  </dd> 
<dt>param=file</dt> 
<dd> <p>reads a file for loading options</p>  </dd>
</dl> <h2>AUTHOR</h2>
<p>The Bio++ Development Team.</p>
