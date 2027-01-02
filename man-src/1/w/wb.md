---
title: "wb(1)"
name: "wb"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wb/"
description: "wb – command-line interface to Wikibase"
---

<p>wb – command-line interface to Wikibase</p> <h2>SYNOPSIS</h2>
<pre><code>wb [options] [command]</code></pre><h2>DESCRIPTION</h2>
<p>A command-line interface to Wikibase</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>output the version number</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display help for command</dd>
</dl> <h3>Commands:</h3>
<dl> 
<dt>add-alias|aa [entity] [language] [aliases]</dt> 
<dd>add one or several aliases to the list of aliases of an entity in a given language</dd> 
<dt>add-claim|ac [entity] [property] [value]</dt> 
<dd>add a claim to an entity</dd> 
<dt>add-qualifier|aq [claim-guid] [property] [value]</dt> 
<dd>add a qualifier to a claim</dd> 
<dt>add-reference|ar [claim-guid] [property] [value]</dt> 
<dd>add a reference to a claim</dd> 
<dt>aliases|a [entity]</dt> 
<dd>display the entity's aliases</dd> 
<dt>claims|c [entity] [property]</dt> 
<dd>display the claims of an entity</dd> 
<dt>config [key] [value]</dt> 
<dd>get and set configuration parameters</dd> 
<dt>convert []</dt> 
<dd>convert batches of external ids to Wikidata ids and vice versa</dd> 
<dt>create-entity|ce [data]</dt> 
<dd>Create a new entity</dd> 
<dt>data|d [entity]</dt> 
<dd>output the entity's data</dd> 
<dt>delete-entity|de [id]</dt> 
<dd>Delete an entity</dd> 
<dt>description|desc [entity]</dt> 
<dd>display the entity's description</dd> 
<dt>edit-entity|ee [data]</dt> 
<dd>Edit an existing entity</dd> 
<dt>generate-template|gt [entity]</dt> 
<dd>output the pre-formatted item's data optimized for edition with `wd edit-item`</dd> 
<dt>hub|h [query]</dt> 
<dd>Open a web page using the Hub, see documentation: https://tools.wmflabs.org/hub/</dd> 
<dt>id [title]</dt> 
<dd>get a Wikidata id from a Wikipedia article title</dd> 
<dt>label|l [entity]</dt> 
<dd>display the entity's label</dd> 
<dt>lang [code]</dt> 
<dd>identify language code and return associated data</dd> 
<dt>lemma [lexeme]</dt> 
<dd>display the lexeme's lemma</dd> 
<dt>merge-entity|me [from-id] [to-id]</dt> 
<dd>Merge an entity into another</dd> 
<dt>move-claim|mc [guid|property-claims-id] [target-entity-id] [target-property-id]</dt> 
<dd>move claims from an entity to another and/or from a property to another</dd> 
<dt>move-qualifier|mq [guid] [hash] [old-property-id] [new-property-id]</dt> 
<dd>move qualifiers of a claim from one property to another</dd> 
<dt>open|o [entity]</dt> 
<dd>open the entity's page on Wikidata website</dd> 
<dt>props|p</dt> 
<dd>output the list of all Wikidata properties</dd> 
<dt>query|q []</dt> 
<dd>generate and run a simple SPARQL query by passing a statement's subject, property, or object, or a couple of those</dd> 
<dt>remove-alias|ra [entity] [language] [aliases]</dt> 
<dd>remove one or several aliases from the list of aliases of an entity in a given language</dd> 
<dt>remove-claim|rc [guids]</dt> 
<dd>remove claims by their GUIDs</dd> 
<dt>remove-qualifier|rq [claim-guid] [qualifiers-hashes]</dt> 
<dd>remove qualifiers from a claim</dd> 
<dt>remove-reference|rr [claim-guid] [references-hashes]</dt> 
<dd>remove references from a claim</dd> 
<dt>revisions|r [entity]</dt> 
<dd>output the entity's revisions data</dd> 
<dt>search|f [search]</dt> 
<dd>search entities</dd> 
<dt>set-alias|sa [entity] [language] [aliases]</dt> 
<dd>set the list of aliases of an entity in a given language</dd> 
<dt>set-description|sd [entity] [language] [description]</dt> 
<dd>set a description on an entity in a given language</dd> 
<dt>set-label|sl [entity] [language] [label]</dt> 
<dd>set a label on an entity in a given language</dd> 
<dt>sparql|s [file.rq]</dt> 
<dd>run a SPARQL query and get its JSON output</dd> 
<dt>summary|u [entity]</dt> 
<dd>display basic information on the requested entity</dd> 
<dt>update-claim|uc [guid] [new-value]</dt> 
<dd>update a claim's value</dd> 
<dt>update-qualifier|uq [claim-guid] [property] [old-value] [new-value]</dt> 
<dd>update a qualifier from an existing value to a new value</dd> 
<dt>help [command]</dt> 
<dd>display help for command</dd>
</dl>
