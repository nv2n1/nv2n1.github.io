---
title: "nvme_sanitize_ssi(2)"
name: "nvme_sanitize_ssi"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_sanitize_ssi/"
description: "enum nvme_sanitize_ssi – Sanitize State Information (SSI)"
---

<p>enum nvme_sanitize_ssi – Sanitize State Information (SSI)</p> <h2>SYNOPSIS</h2>
<p>enum nvme_sanitize_ssi { NVME_SANITIZE_SSI_SANS_SHIFT , NVME_SANITIZE_SSI_SANS_MASK , NVME_SANITIZE_SSI_FAILS_SHIFT , NVME_SANITIZE_SSI_FAILS_MASK , NVME_SANITIZE_SSI_IDLE , NVME_SANITIZE_SSI_RESTRICT_PROCESSING , NVME_SANITIZE_SSI_RESTRICT_FAILURE , NVME_SANITIZE_SSI_UNRESTRICT_PROCESSING , NVME_SANITIZE_SSI_UNRESTRICT_FAILURE , NVME_SANITIZE_SSI_MEDIA_VERIFICATION , NVME_SANITIZE_SSI_POST_VERIF_DEALLOC</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_SANITIZE_SSI_SANS_SHIFT</dt> 
<dd>Shift amount to get the value of Sanitize State from Sanitize State Information (SSI) field.</dd> 
<dt>NVME_SANITIZE_SSI_SANS_MASK</dt> 
<dd>Mask to get the value of Sanitize State from Sanitize State Information (SSI) field.</dd> 
<dt>NVME_SANITIZE_SSI_FAILS_SHIFT</dt> 
<dd>Shift amount to get the value of Failure State from Sanitize State Information (SSI) field.</dd> 
<dt>NVME_SANITIZE_SSI_FAILS_MASK</dt> 
<dd>Mask to get the value of Failure State from Sanitize State Information (SSI) field.</dd> 
<dt>NVME_SANITIZE_SSI_IDLE</dt> 
<dd>No sanitize operation is in process.</dd> 
<dt>NVME_SANITIZE_SSI_RESTRICT_PROCESSING</dt> 
<dd>The Sanitize operation is in Restricted Processing State.</dd> 
<dt>NVME_SANITIZE_SSI_RESTRICT_FAILURE</dt> 
<dd>The Sanitize operation is in Restricted Failure State. This state is entered if sanitize processing was performed in the Restricted Processing state and sanitize processing failed or a failure occurred during deallocation of media allocated for user data in the Post-Verification Deallocation state.</dd> 
<dt>NVME_SANITIZE_SSI_UNRESTRICT_PROCESSING</dt> 
<dd>The Sanitize operation is in Unrestricted Processing State.</dd> 
<dt>NVME_SANITIZE_SSI_UNRESTRICT_FAILURE</dt> 
<dd>The Sanitize operation is in Unrestricted Failure State. This state is entered if sanitize processing was performed in the Unrestricted Processing state and sanitize processing failed or a failure occurred during deallocation of media allocated for user data in the Post-Verification.</dd> 
<dt>NVME_SANITIZE_SSI_MEDIA_VERIFICATION</dt> 
<dd>The Sanitize operation is in Media Verification State. In this state, the sanitize processing completed successfully, and all media allocated for user data in the sanitization target is readable by the host for purposes of verifying sanitization.</dd> 
<dt>NVME_SANITIZE_SSI_POST_VERIF_DEALLOC</dt> 
<dd>The Sanitize operation is in Post-Verification Deallocation State. In this state, the controller shall deallocate all media allocated for user data in the sanitization target.</dd>
</dl>
