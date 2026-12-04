import pygame


class Sprite:
    """Mixin providing sprite sheet region extraction."""

    def get_sprite(self, file_path: str, x: int, y: int,
                   width: int, height: int) -> pygame.Surface:
        """Extract a sprite region from a sprite sheet image.

        Args:
            file_path: Path to the sprite sheet image.
            x: X coordinate of the sprite region within the sheet.
            y: Y coordinate of the sprite region within the sheet.
            width: Width of the sprite region.
            height: Height of the sprite region.

        Returns:
            A surface containing the extracted sprite, with alpha channel.
        """
        source_image = pygame.image.load(file_path)
        image = pygame.Surface((width, height), pygame.SRCALPHA)

        src_w, src_h = source_image.get_size()

        for j in range(height):
            for i in range(width):
                if x + i < src_w and y + j < src_h:
                    image.set_at((i, j), source_image.get_at((x + i, y + j)))

        return image
