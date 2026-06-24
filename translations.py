"""
Translations module.

This module stores interface text in multiple languages.
"""

TRANSLATIONS = {
    "en": {
        "app_title": "Morse Code Converter",
        "main_title": "Text and Morse Code Converter",
        "input": "Input:",
        "output": "Output:",
        "text_to_morse": "Text → Morse",
        "morse_to_text": "Morse → Text",
        "play": "Play",
        "pause": "Pause",
        "resume": "Resume",
        "stop": "Stop",
        "copy": "Copy",
        "save": "Save",
        "show_history": "Show History",
        "export_csv": "Export CSV",
        "export_json": "Export JSON",
        "clear_history": "Clear History",
        "clear_fields": "Clear Fields",
        "dark_mode": "Dark Mode",
        "light_mode": "Light Mode",
        "search_history": "Search history:",
        "search": "Search",
        "language": "Language:",
        "preserve_international": "Preserve international Morse symbols",
        "dot_duration": "Dot duration in ms",
        "frequency": "Frequency in Hz",
        "volume": "Volume %",
        "animation_label": "Morse animation:",
        "no_result_save": "There is no result to save.",
        "no_result_copy": "There is no result to copy.",
        "no_morse_play": "There is no Morse code to play.",
        "saved_success": "Result saved successfully.",
        "copied": "Result copied to clipboard.",
        "confirm_clear_history": "Are you sure you want to clear the conversion history?",
        "history_cleared": "Conversion history cleared.",
        "csv_exported": "History exported to CSV successfully.",
        "json_exported": "History exported to JSON successfully.",
        "warning": "Warning",
        "success": "Success",
        "confirm": "Confirm",
        "copied_title": "Copied",
        "history_title": "Conversion History",
        "history_search_results": "History Search Results",
        "shortcuts": (
            "Shortcuts: Ctrl+M Text→Morse | Ctrl+T Morse→Text | Ctrl+P Play | "
            "Ctrl+Space Pause/Resume | Ctrl+Q Stop | Ctrl+S Save | Ctrl+C Copy | "
            "Ctrl+D Dark Mode | Ctrl+H History | Ctrl+E Export CSV"
        ),
    },

    "pt": {
        "app_title": "Conversor de Código Morse",
        "main_title": "Conversor de Texto e Código Morse",
        "input": "Entrada:",
        "output": "Saída:",
        "text_to_morse": "Texto → Morse",
        "morse_to_text": "Morse → Texto",
        "play": "Tocar",
        "pause": "Pausar",
        "resume": "Continuar",
        "stop": "Parar",
        "copy": "Copiar",
        "save": "Guardar",
        "show_history": "Ver Histórico",
        "export_csv": "Exportar CSV",
        "export_json": "Exportar JSON",
        "clear_history": "Limpar Histórico",
        "clear_fields": "Limpar Campos",
        "dark_mode": "Modo Escuro",
        "light_mode": "Modo Claro",
        "search_history": "Pesquisar histórico:",
        "search": "Pesquisar",
        "language": "Idioma:",
        "preserve_international": "Preservar símbolos Morse internacionais",
        "dot_duration": "Duração do ponto em ms",
        "frequency": "Frequência em Hz",
        "volume": "Volume %",
        "animation_label": "Animação Morse:",
        "no_result_save": "Não existe resultado para guardar.",
        "no_result_copy": "Não existe resultado para copiar.",
        "no_morse_play": "Não existe Código Morse para tocar.",
        "saved_success": "Resultado guardado com sucesso.",
        "copied": "Resultado copiado para a área de transferência.",
        "confirm_clear_history": "Tens a certeza de que queres limpar o histórico?",
        "history_cleared": "Histórico limpo com sucesso.",
        "csv_exported": "Histórico exportado para CSV com sucesso.",
        "json_exported": "Histórico exportado para JSON com sucesso.",
        "warning": "Aviso",
        "success": "Sucesso",
        "confirm": "Confirmar",
        "copied_title": "Copiado",
        "history_title": "Histórico de Conversões",
        "history_search_results": "Resultados da Pesquisa no Histórico",
        "shortcuts": (
            "Atalhos: Ctrl+M Texto→Morse | Ctrl+T Morse→Texto | Ctrl+P Tocar | "
            "Ctrl+Space Pausar/Continuar | Ctrl+Q Parar | Ctrl+S Guardar | Ctrl+C Copiar | "
            "Ctrl+D Modo Escuro | Ctrl+H Histórico | Ctrl+E Exportar CSV"
        ),
    },
}


def translate(language, key):
    """
    Return translated text for a key.

    Falls back to English if the language or key does not exist.
    """
    return TRANSLATIONS.get(language, TRANSLATIONS["en"]).get(
        key,
        TRANSLATIONS["en"].get(key, key)
    )