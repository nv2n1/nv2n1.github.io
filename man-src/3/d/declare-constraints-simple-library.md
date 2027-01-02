---
title: "Declare::Constraints::Simple::Library(3)"
name: "declare-constraints-simple-library"
section: "3"
letter: "d"
url: "/docs/linux/man/3-declare-constraints-simple-library/"
description: "Declare::Constraints::Simple::Library – Constraint Library Bundle"
---

<p>Declare::Constraints::Simple::Library – Constraint Library Bundle</p> <h2>DESCRIPTION</h2>
<p>This module functions as bundle of all default libraries, and as map and/or reference of said ones.</p> <h2>LIBRARIES</h2>
<dl> 
<dt>Declare::Constraints::Simple::Library::General</dt> 
<dd>General constraints and constraint-like elements that affect the whole framework. <p>Provides: &quot;Message&quot;, &quot;Scope&quot;, &quot;SetResult&quot;, &quot;IsValid&quot;, &quot;ReturnTrue&quot;, &quot;ReturnFalse&quot;</p> </dd> 
<dt>Declare::Constraints::Simple::Library::Scalar</dt> 
<dd>Constraints for scalar value validation. <p>Provides: &quot;Matches&quot;, &quot;IsDefined&quot;, &quot;HasLength&quot;, &quot;IsOneOf&quot;, &quot;IsTrue&quot;, &quot;IsEq&quot;</p> </dd> 
<dt>Declare::Constraints::Simple::Library::Numerical</dt> 
<dd>These validate values by their numerical properties. <p>Provides: &quot;IsNumber&quot;, &quot;IsInt&quot;</p> </dd> 
<dt>Declare::Constraints::Simple::Library::OO</dt> 
<dd>For validation of values in an object oriented manner. <p>Provides: &quot;IsA&quot;, &quot;IsClass&quot;, &quot;IsObject&quot;, &quot;HasMethods&quot;</p> </dd> 
<dt>Declare::Constraints::Simple::Library::Referencial</dt> 
<dd>These can validate properties by their reference types. <p>Provides: &quot;IsRefType&quot;, &quot;IsScalarRef&quot;, &quot;IsArrayRef&quot;, &quot;IsHashRef&quot;, &quot;IsCodeRef&quot;, &quot;IsRegex&quot;</p> </dd> 
<dt>Declare::Constraints::Simple::Library::Array</dt> 
<dd>These constraints deal with array references and their contents. <p>Provides: &quot;HasArraySize&quot;, OnArrayElements, OnEvenElements, OnOddElements</p> </dd> 
<dt>Declare::Constraints::Simple::Library::Hash</dt> 
<dd>All constraints appliable to hash references as well as their keys and values. <p>Provides: &quot;HasAllKeys&quot;, &quot;OnHashKeys&quot;</p> </dd> 
<dt>Declare::Constraints::Simple::Library::Operators</dt> 
<dd>Operators can be used in any place a constraint can be used, as their implementations are similar. <p>Provides: &quot;And&quot;, &quot;Or&quot;, &quot;XOr&quot;, &quot;Not&quot;, &quot;CaseValid&quot;</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Declare::Constraints::Simple</p> <h2>AUTHOR</h2>
<p>Robert 'phaylon' Sedlacek &quot;&lt;phaylon@dunkelheit.at&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This module is free software, you can redistribute it and/or modify it under the same terms as perl itself.</p>
