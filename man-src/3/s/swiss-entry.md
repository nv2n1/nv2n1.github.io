---
title: "SWISS::Entry(3)"
name: "swiss-entry"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swiss-entry/"
description: "SWISS::Entry"
---

<p>SWISS::Entry</p> <h2>Description</h2>
<p>Main module to handle SWISS-PROT entries. One Entry object represents one SWISS-PROT entry and provides an API for its modification.</p>
<p>The basic concept is the idea of lazy parsing. If an Entry object is created from the entry in flat file format, the text is simply stored in the private text attribute of the entry object. The member objects of the entry are only created if they are dereferenced.</p> <h2>Example</h2>
<p>This minimum program reads entries from a file in SWISS-PROT format and prints the primary accession number for each of the entries.</p> <h2>Attributes</h2>
<p>The following attributes represent member objects. They can be accessed like e.g. $entry-&gt;IDs</p>
<dl> 
<dt>IDs</dt> 
<dd>ID line object</dd> 
<dt>ACs</dt> 
 
<dt>DTs</dt> 
 
<dt>DEs</dt> 
 
<dt>GNs</dt> 
 
<dt>OSs</dt> 
 
<dt>OCs</dt> 
 
<dt>Refs</dt> 
<dd>The reference block object</dd> 
<dt>CCs</dt> 
 
<dt>KWs</dt> 
 
<dt>DRs</dt> 
 
<dt>FTs</dt> 
 
<dt>Stars</dt> 
<dd>Object for the annotator's section stored in the ** lines.</dd> 
<dt>SQs</dt> 
<dd>The sequence object.</dd>
</dl> <h2>Methods</h2>
<dl> 
<dt>new</dt> 
<dd>Return a new Entry object</dd> 
<dt>initialize</dt> 
<dd>Initialise an Entry object and return it.</dd> 
<dt>update [force]</dt> 
<dd>Update an entry. The content of the member objects is written back into the private text attribute of the entry if necessary. If $force is true, an update of all member objects is forced.</dd> 
<dt>reformat</dt> 
<dd>Reformat all fields of an entry.</dd> 
<dt>fromText $text [, $fullParse[, $removeInternalComments]]</dt> 
<dd>Create an Entry object from the text $text. If $fullParse is true, the entry is parsed at creation time. Otherwise the individual line objects are only created if they are dereferenced. If $removeInternalComments is true, wild comments and indentation will be removed from the text before the parsing is done. [NOTE: wild comments are lines starting with a double asterisk located outside the Stars section, and indented lines are lines starting with spaces. Both are used internally by SWISS-PROT annotators during their work and excluded from internal and external releases.]</dd> 
<dt>toText [$insertInternalComments]</dt> 
<dd>Return the entry in flat file text format. If internal comments and indentation have been removed as specified in the parameters to <b>fromText()</b>, you may wish to reinsert them in the text output by setting $insertInternalComments to true.</dd> 
<dt>toFasta [isoformName]</dt> 
<dd>Return the entry in Fasta format (canonical/displayed sequence if no isoform name provided)</dd> 
<dt>isoFormNames [all]</dt> 
<dd>Return the list of (filtered for not: External|Displayed|Not described|Unknown) isoform names. If all is true: list all isoform names</dd> 
<dt>isoIds [isoformName]</dt> 
<dd>Return list of isoform Ids for a particular isoform name (isoIds for canonical/displayed if no isoform name provided)</dd> 
<dt>isoId [isoformName]</dt> 
<dd>Return primary isoform Id for a particular isoform name (primary isoId for canonical/displayed if no isoform name provided)</dd> 
<dt>isoFormSequence [isoform name]</dt> 
<dd>Return the raw sequence for a specified isoform name (raw canonical sequence if no isoform name provided)</dd> 
<dt>equal</dt> 
<dd>Returns True if two entries are equal, False otherwise</dd>
</dl>
<p>The following methods are provided for your convenience. They are shortcuts for methods of the individual line objects.</p>
<dl> 
<dt>ID</dt> 
<dd>Returns the primary ID of the entry.</dd> 
<dt>AC</dt> 
<dd>Returns the primary AC of the entry.</dd> 
<dt>SQ</dt> 
<dd>Returns the sequence of the entry.</dd> 
<dt>EV</dt> 
<dd>Returns the EV (evidence) object of an entry. SWISS-PROT internal method.</dd>
</dl> <h3>Data access methods</h3>
<dl> 
<dt>text</dt> 
<dd>Returns the current text of the entry. <b>Quick and dirty!</b> No update of the text is performed before.</dd> 
<dt>database_code</dt> 
<dd>Is it a SWISS-PROT, TREMBL or TREMBLNEW entry? database_code tries to find it out. Return values are S for SWISS-PROT, 3 for TREMBL, Q for TREMBLNEW, ? for unknown.</dd> 
<dt>isFragment</dt> 
<dd>Returns true if the DE line indicates a fragment, or of the entry contains a NON_CONS or NON_TER feature.</dd> 
<dt>isCurated</dt> 
<dd>Returns 1 if the entry is a curated entry, 0 otherwise. <p>SWISS-PROT internal use only.</p> </dd>
</dl> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 731:</dt> 
<dd>=over without closing =back</dd>
</dl>
