<template>
  <div class="container">
    <h1>OCR Management System</h1>

    <div class="toolbar">
      <input type="file" @change="handleFile" />

      <button @click="uploadImage" :disabled="!selectedFile || loading">
        {{ loading ? "Processing..." : "Upload & OCR" }}
      </button>
    </div>

    <div v-if="previewUrl || result" class="ocr-layout">
      <!-- Image Panel -->
      <div class="image-panel">
        <h3>Uploaded Image</h3>

        <img v-if="previewUrl" :src="previewUrl" alt="Preview" />
      </div>

      <!-- Data Panel -->
      <div class="data-panel" v-if="result">
        <h3>Extracted Data</h3>

        <table>
          <tbody>
            <tr v-for="(value, key) in result.ocr_result" :key="key">
              <td class="label">
                {{ formatLabel(key) }}
              </td>

              <td>
                <pre class="cell-content"
                  >{{ formatValue(value) }}
                </pre>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from "vue";
import axios from "axios";

const selectedFile = ref(null);
const previewUrl = ref(null);

const result = ref(null);

const loading = ref(false);

function handleFile(event) {
  selectedFile.value = event.target.files[0];

  if (selectedFile.value) {
    previewUrl.value = URL.createObjectURL(selectedFile.value);
  }
}

async function uploadImage() {
  if (!selectedFile.value) return;

  loading.value = true;

  try {
    const formData = new FormData();

    formData.append("image", selectedFile.value);

    const response = await axios.post("http://127.0.0.1:8000/ocr", formData, {
      headers: {
        "Content-Type": "multipart/form-data",
      },
    });

    result.value = response.data;
  } catch (error) {
    console.error(error);

    alert("OCR failed");
  }

  loading.value = false;
}

function formatValue(value) {
  if (typeof value === "object" && value !== null) {
    return JSON.stringify(value, null, 2);
  }

  return value;
}

function formatLabel(label) {
  return label.replaceAll("_", " ").replace(/\b\w/g, (c) => c.toUpperCase());
}
</script>

<style>
.container {
  max-width: 1400px;
  margin: 30px auto;
  padding: 20px;
  font-family: Arial, sans-serif;
}

.toolbar {
  margin-bottom: 20px;
}

button {
  margin-left: 10px;
  padding: 8px 15px;
  cursor: pointer;
}

.ocr-layout {
  display: flex;
  gap: 25px;
  align-items: flex-start;
}

.image-panel {
  flex: 1;
}

.image-panel img {
  width: 100%;
  border: 1px solid #ddd;
  border-radius: 8px;
}

.data-panel {
  flex: 1.5;
}

table {
  width: 100%;
  border-collapse: collapse;
}

td {
  border: 1px solid #ddd;
  padding: 10px;
  vertical-align: top;
}

.label {
  width: 220px;
  font-weight: bold;
  background: #f5f5f5;
}

.cell-content {
  margin: 0;
  white-space: pre-wrap;
  word-break: break-word;
  background: transparent;
}
</style>
